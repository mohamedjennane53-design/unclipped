// Unclipped "Twitch VOD clip checker" Worker (Cloudflare Workers, no dependencies).
//
// GET /vod/<id>  ->  { title, channel, duration, clips, histogram }
//   duration  : VOD length in seconds
//   clips     : number of public Twitch clips placed in this VOD (at most MAX_CLIPS)
//   histogram : clips per BIN_S-second slice of the VOD, from the start
// Nothing else leaves the Worker: no clip list, no clip URL, no exact timecode.
//
// Secrets (wrangler secret put): TWITCH_CLIENT_ID, TWITCH_CLIENT_SECRET. Variable: ALLOWED_ORIGINS (comma list).
// No cookies, no logs of IPs: the rate limit keys on an HMAC of the IP and the current hour, kept up to 1 hour.

export const BIN_S = 300;            // 5-minute histogram slices
export const MAX_CLIPS = 1000;       // stop counting there
export const CACHE_S = 15 * 60;      // one answer per VOD for 15 minutes
export const RATE_LIMIT = 20;        // requests per IP per clock hour
export const MAX_TWITCH_REQUESTS = 48; // the free plan allows 50 outgoing requests per call
const DAYS_AFTER = 7;                // clips are still made days after the stream
const MAX_STREAM_WINDOWS = 30;
const AFTER_STREAM_H = [6, 12, 24, 48, 72, 120, 168]; // window ends, in hours after the stream
const HOUR = 3600_000;

// ------------------------------------------------------------------------------------------- pure helpers

/** VOD id from a bare id or a twitch.tv/videos/<id> link (www., m., /<channel>/videos/<id>); null otherwise. */
export function parseVodId(input) {
  const s = String(input ?? "").trim();
  if (/^\d{5,12}$/.test(s)) return s;
  const m = s.match(/^(?:https?:\/\/)?(?:(?:www|m)\.)?twitch\.tv\/(?:[A-Za-z0-9_]+\/)?videos?\/(\d{5,12})(?:[/?#].*)?$/i);
  return m ? m[1] : null;
}

/** Helix duration "3h8m33s" -> seconds (0 if unreadable). */
export function parseDuration(text) {
  const m = String(text).match(/^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?$/);
  if (!m || !text) return 0;
  return (Number(m[1] || 0) * 3600) + (Number(m[2] || 0) * 60) + Number(m[3] || 0);
}

/**
 * Contiguous [start, end) windows (ms) for Get Clips: 1 h slices over the stream (Helix loses clips on long
 * ranges), wider when the stream is very long, then growing slices up to 7 days after it, never past now.
 */
export function clipWindows(startMs, durationS, nowMs) {
  const endMs = startMs + durationS * 1000;
  const step = Math.max(1, Math.ceil(durationS / 3600 / MAX_STREAM_WINDOWS)) * HOUR;
  const edges = [];
  for (let t = startMs; t < endMs; t += step) edges.push(t);
  edges.push(endMs);
  for (const h of AFTER_STREAM_H) edges.push(endMs + Math.min(h, DAYS_AFTER * 24) * HOUR);
  const out = [];
  for (let i = 0; i + 1 < edges.length; i++) {
    const a = edges[i];
    const b = Math.min(edges[i + 1], nowMs);
    if (b > a) out.push([a, b]);
  }
  return out;
}

function histogramOf(offsets, durationS) {
  const bins = new Array(Math.max(1, Math.ceil(durationS / BIN_S))).fill(0);
  for (const o of offsets) bins[Math.min(bins.length - 1, Math.max(0, Math.floor(o / BIN_S)))] += 1;
  return bins;
}

const iso = (ms) => new Date(ms).toISOString().replace(/\.\d{3}Z$/, "Z");

// ------------------------------------------------------------------------------------------- storage

/** In-memory store with expiry (tests, and the first layer at the edge). */
export function memoryStore(limit = 5000) {
  const map = new Map();
  return {
    async get(key, now) {
      const e = map.get(key);
      if (!e) return null;
      if (e.exp <= now) { map.delete(key); return null; }
      return e.value;
    },
    async set(key, value, ttlS, now) {
      if (map.size >= limit) {
        for (const [k, e] of map) if (e.exp <= now) map.delete(k);
        if (map.size >= limit) map.delete(map.keys().next().value);
      }
      map.set(key, { value, exp: now + ttlS * 1000 });
    },
    keys: () => map.keys(),
  };
}

/** Edge store: memory of this isolate, then the Cloudflare cache of the data centre (shared by its isolates). */
function edgeStore() {
  const mem = memoryStore();
  const cache = globalThis.caches && globalThis.caches.default;
  const url = (key) => `https://unclipped-check.internal/${encodeURIComponent(key)}`;
  return {
    async get(key, now) {
      const hit = await mem.get(key, now);
      if (hit !== null || !cache) return hit;
      try {
        const res = await cache.match(url(key));
        return res ? await res.json() : null;
      } catch { return null; }
    },
    async set(key, value, ttlS, now) {
      await mem.set(key, value, ttlS, now);
      if (!cache) return;
      try {
        await cache.put(url(key), new Response(JSON.stringify(value),
          { headers: { "Content-Type": "application/json", "Cache-Control": `max-age=${Math.max(1, Math.round(ttlS))}` } }));
      } catch { /* the memory layer is enough */ }
    },
  };
}

// ------------------------------------------------------------------------------------------- Twitch

class TwitchError extends Error {
  constructor(code, retryAfter = 0) { super(code); this.code = code; this.retryAfter = retryAfter; }
}
class BudgetSpent extends Error {}

let appToken = null; // { value, exp } — this isolate only, never written to a cache
export function resetTokenForTests() { appToken = null; }

function twitchClient(env, fetchFn, now) {
  let used = 0;
  const spend = () => {
    if (used >= MAX_TWITCH_REQUESTS) throw new BudgetSpent();
    used += 1;
  };

  async function token(fresh) {
    if (!fresh && appToken && appToken.exp > now + 60_000) return appToken.value;
    spend();
    let res;
    try {
      res = await fetchFn("https://id.twitch.tv/oauth2/token", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams({ client_id: env.TWITCH_CLIENT_ID, client_secret: env.TWITCH_CLIENT_SECRET,
                                    grant_type: "client_credentials" }).toString(),
      });
    } catch { throw new TwitchError("twitch_unavailable"); }
    if (res.status === 429) throw new TwitchError("twitch_quota", retryAfterOf(res, now));
    if (!res.ok) throw new TwitchError("twitch_unavailable");
    const body = await res.json();
    appToken = { value: body.access_token, exp: now + Number(body.expires_in || 3600) * 1000 };
    return appToken.value;
  }

  async function helix(path, params, retried = false) {
    const t = await token(retried);
    spend();
    let res;
    try {
      res = await fetchFn(`https://api.twitch.tv/helix/${path}?${new URLSearchParams(params)}`,
        { headers: { "Client-Id": env.TWITCH_CLIENT_ID, Authorization: `Bearer ${t}` } });
    } catch { throw new TwitchError("twitch_unavailable"); }
    if (res.status === 401 && !retried) { appToken = null; return helix(path, params, true); }
    if (res.status === 429) throw new TwitchError("twitch_quota", retryAfterOf(res, now));
    if (res.status === 404 && path === "videos") throw new TwitchError("vod_not_found");
    if (!res.ok) throw new TwitchError("twitch_unavailable");
    return res.json();
  }

  return { helix };
}

function retryAfterOf(res, now) {
  const reset = Number(res.headers.get("Ratelimit-Reset"));
  return reset ? Math.max(1, Math.ceil(reset - now / 1000)) : 60;
}

/** The checker itself: Get Videos, then Get Clips window by window, then the aggregate. */
async function checkVod(vodId, env, fetchFn, now) {
  const twitch = twitchClient(env, fetchFn, now);
  const videos = await twitch.helix("videos", { id: vodId });
  const video = videos.data && videos.data[0];
  if (!video) throw new TwitchError("vod_not_found");
  // Helix sometimes says "public" for subscriber-only VODs; clips are public either way, so we still count them.
  if (video.viewable && video.viewable !== "public") throw new TwitchError("subscriber_only");

  const duration = parseDuration(video.duration);
  const seen = new Set();
  const offsets = [];
  try {
    windows: for (const [a, b] of clipWindows(Date.parse(video.created_at), duration, now)) {
      let cursor = "";
      do {
        const params = { broadcaster_id: video.user_id, started_at: iso(a), ended_at: iso(b), first: "100" };
        if (cursor) params.after = cursor;
        const page = await twitch.helix("clips", params);
        for (const c of page.data || []) {
          if (c.video_id !== vodId || c.vod_offset == null || seen.has(c.id)) continue;
          seen.add(c.id);
          offsets.push(Number(c.vod_offset));
          if (offsets.length >= MAX_CLIPS) break windows;
        }
        cursor = (page.pagination && page.pagination.cursor) || "";
      } while (cursor);
    }
  } catch (e) {
    if (!(e instanceof BudgetSpent)) throw e; // out of requests: what we have is a minimum, like every count
  }
  return { title: String(video.title || ""), channel: String(video.user_name || video.user_login || ""), duration,
           clips: offsets.length, histogram: histogramOf(offsets, duration) };
}

// ------------------------------------------------------------------------------------------- HTTP

const STATUS = { invalid_vod: 400, origin_not_allowed: 403, subscriber_only: 403, vod_not_found: 404, not_found: 404,
                 method_not_allowed: 405, rate_limited: 429, not_configured: 500, twitch_unavailable: 502,
                 twitch_quota: 503 };

function allowedOrigin(request, env) {
  const origin = request.headers.get("Origin");
  const list = String(env.ALLOWED_ORIGINS || "https://getunclipped.app").split(",").map((s) => s.trim()).filter(Boolean);
  return origin && list.includes(origin) ? origin : null;
}

function reply(body, status, origin, extra = {}) {
  const headers = { "Content-Type": "application/json; charset=utf-8", "X-Content-Type-Options": "nosniff",
                    Vary: "Origin", "Cache-Control": "no-store", ...extra };
  if (origin) {
    headers["Access-Control-Allow-Origin"] = origin;
    headers["Access-Control-Expose-Headers"] = "Retry-After";
  }
  return new Response(body === null ? null : JSON.stringify(body), { status, headers });
}
const fail = (code, origin, extra) => reply({ error: code }, STATUS[code], origin, extra);

async function ipKey(ip, secret, hour) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" },
                                            false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(`${ip}|${hour}`));
  return "rl:" + [...new Uint8Array(sig)].slice(0, 16).map((b) => b.toString(16).padStart(2, "0")).join("");
}

/** deps: { fetch, store, now } — injected by the tests and the local dev server. */
export async function handle(request, env, deps) {
  const now = deps.now();
  const origin = allowedOrigin(request, env);
  const url = new URL(request.url);

  if (request.method === "OPTIONS") {
    return reply(null, origin ? 204 : 403, origin, { "Access-Control-Allow-Methods": "GET, OPTIONS",
                                                       "Access-Control-Max-Age": "86400" });
  }
  if (!origin) return fail("origin_not_allowed", null);
  const route = url.pathname.match(/^\/vod\/([^/]*)\/?$/);
  if (!route) return fail("not_found", origin);
  if (request.method !== "GET") return fail("method_not_allowed", origin, { Allow: "GET, OPTIONS" });
  if (!env.TWITCH_CLIENT_ID || !env.TWITCH_CLIENT_SECRET) return fail("not_configured", origin);

  const hour = Math.floor(now / HOUR);
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  const rlKey = await ipKey(ip, env.TWITCH_CLIENT_SECRET, hour);
  const used = (await deps.store.get(rlKey, now)) || 0;
  const untilNextHour = Math.ceil(((hour + 1) * HOUR - now) / 1000);
  if (used >= RATE_LIMIT) return fail("rate_limited", origin, { "Retry-After": String(untilNextHour) });
  await deps.store.set(rlKey, used + 1, untilNextHour, now);

  const vodId = /^\d{5,12}$/.test(route[1]) ? route[1] : null;
  if (!vodId) return fail("invalid_vod", origin);

  const cacheKey = `vod:${vodId}`;
  let result = await deps.store.get(cacheKey, now);
  if (!result) {
    try {
      result = await checkVod(vodId, env, deps.fetch, now);
    } catch (e) {
      if (e instanceof TwitchError) {
        return fail(e.code, origin, e.retryAfter ? { "Retry-After": String(e.retryAfter) } : {});
      }
      return fail("twitch_unavailable", origin);
    }
    await deps.store.set(cacheKey, result, CACHE_S, now);
  }
  return reply(result, 200, origin, { "Cache-Control": `public, max-age=${CACHE_S}` });
}

const store = edgeStore();

export default {
  fetch(request, env) {
    return handle(request, env, { fetch: (u, i) => fetch(u, i), store, now: () => Date.now() });
  },
};
