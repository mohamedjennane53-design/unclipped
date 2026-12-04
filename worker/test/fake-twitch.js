// A fake Twitch (id.twitch.tv + api.twitch.tv/helix) for the tests and the local dev server. No network.
// Get Clips filters by created_at inside [started_at, ended_at) and pages 100 at a time, like Helix.

export const VOD_ID = "2000000001";
export const STREAM_START = "2026-11-30T18:00:00Z";

export function makeVideo(over = {}) {
  return {
    id: VOD_ID, stream_id: "41000000001", user_id: "555", user_login: "streamer", user_name: "Streamer",
    title: "Big stream day", description: "", created_at: STREAM_START, published_at: STREAM_START,
    url: `https://www.twitch.tv/videos/${VOD_ID}`, thumbnail_url: "", viewable: "public", view_count: 10,
    language: "en", type: "archive", duration: "2h10m0s", muted_segments: null, ...over,
  };
}

// One clip `minutes` into the stream, created `createdAfterS` seconds after that point.
export function makeClip(i, minutes, over = {}) {
  const startMs = Date.parse(STREAM_START);
  const created = new Date(startMs + minutes * 60_000 + (over.createdAfterS ?? 30) * 1000).toISOString();
  const clip = {
    id: `Clip${i}`, url: `https://clips.twitch.tv/Clip${i}`, embed_url: `https://clips.twitch.tv/embed?clip=Clip${i}`,
    broadcaster_id: "555", broadcaster_name: "Streamer", creator_id: "9", creator_name: "someone",
    video_id: VOD_ID, game_id: "1", language: "en", title: `clip ${i}`, view_count: 3,
    created_at: created, thumbnail_url: "", duration: 30, vod_offset: minutes * 60, is_featured: false, ...over,
  };
  delete clip.createdAfterS;
  return clip;
}

export function fakeTwitch({ video = makeVideo(), clips = [], videoStatus = 200, clipsStatus = 200,
                             tokenStatus = 200, duplicateFirstPage = false, rejectFirstToken = false } = {}) {
  const calls = [];
  let tokens = 0;
  const json = (status, body, headers = {}) =>
    new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", ...headers } });

  async function fetch(input, init = {}) {
    const url = new URL(typeof input === "string" ? input : input.url);
    calls.push(url);
    if (url.host === "id.twitch.tv") {
      if (tokenStatus !== 200) return json(tokenStatus, { status: tokenStatus, message: "invalid client" });
      const body = new URLSearchParams(init.body);
      if (body.get("grant_type") !== "client_credentials" || !body.get("client_secret")) return json(400, {});
      tokens += 1;
      return json(200, { access_token: `token${tokens}`, expires_in: 5_000_000, token_type: "bearer" });
    }
    const auth = new Headers(init.headers).get("Authorization");
    if (rejectFirstToken && auth === "Bearer token1") return json(401, { status: 401, message: "Invalid OAuth token" });
    if (!auth || !new Headers(init.headers).get("Client-Id")) return json(401, { status: 401 });
    if (url.pathname === "/helix/videos") {
      if (videoStatus === 429) return json(429, { status: 429 }, { "Ratelimit-Reset": String(Math.floor(Date.now() / 1000) + 40) });
      if (videoStatus !== 200) return json(videoStatus, { status: videoStatus, message: "Not Found" });
      return json(200, { data: video && url.searchParams.get("id") === video.id ? [video] : [], pagination: {} });
    }
    if (url.pathname === "/helix/clips") {
      if (clipsStatus === 429) return json(429, { status: 429 }, { "Ratelimit-Reset": String(Math.floor(Date.now() / 1000) + 40) });
      if (clipsStatus !== 200) return json(clipsStatus, { status: clipsStatus });
      const from = Date.parse(url.searchParams.get("started_at"));
      const to = Date.parse(url.searchParams.get("ended_at"));
      const first = Number(url.searchParams.get("first"));
      const offset = Number(url.searchParams.get("after") || 0);
      const inWindow = clips.filter((c) => {
        const t = Date.parse(c.created_at);
        return c.broadcaster_id === url.searchParams.get("broadcaster_id") && t >= from && t < to;
      });
      let page = inWindow.slice(offset, offset + first);
      if (duplicateFirstPage && offset === 0 && page.length) page = page.concat(page.slice(0, 3)); // Helix sends duplicates
      const next = offset + first < inWindow.length ? String(offset + first) : undefined;
      return json(200, { data: page, pagination: next ? { cursor: next } : {} });
    }
    return json(404, { status: 404 });
  }

  return { fetch, calls, helixCalls: () => calls.filter((u) => u.host !== "id.twitch.tv").length, tokenCalls: () => tokens };
}
