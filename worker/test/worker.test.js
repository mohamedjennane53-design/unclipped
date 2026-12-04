import assert from "node:assert/strict";
import { beforeEach, describe, test } from "node:test";

import { BIN_S, clipWindows, handle, memoryStore, parseDuration, parseVodId, resetTokenForTests } from "../src/index.js";
import { fakeTwitch, makeClip, makeVideo, STREAM_START, VOD_ID } from "./fake-twitch.js";

const ORIGIN = "https://getunclipped.app";
const ENV = { TWITCH_CLIENT_ID: "public-id", TWITCH_CLIENT_SECRET: "test-secret", ALLOWED_ORIGINS: ORIGIN };
const NOW = Date.parse("2026-12-04T12:00:00Z"); // 3.7 days after the stream

function req(id = VOD_ID, { origin = ORIGIN, ip = "203.0.113.7", method = "GET", path } = {}) {
  const headers = { "CF-Connecting-IP": ip };
  if (origin) headers.Origin = origin;
  return new Request(`https://check.example.workers.dev${path ?? `/vod/${id}`}`, { method, headers });
}

let store;
beforeEach(() => { store = memoryStore(); resetTokenForTests(); });

async function call(twitch, request = req(), { now = NOW, env = ENV } = {}) {
  const res = await handle(request, env, { fetch: twitch.fetch, store, now: () => now });
  const text = await res.text();
  return { res, text, body: text ? JSON.parse(text) : null };
}

describe("input", () => {
  test("parseVodId accepts a bare id or a twitch.tv/videos link and nothing else", () => {
    assert.equal(parseVodId("2000000001"), "2000000001");
    assert.equal(parseVodId(" https://www.twitch.tv/videos/2000000001?t=1h2m3s "), "2000000001");
    assert.equal(parseVodId("twitch.tv/videos/2000000001"), "2000000001");
    assert.equal(parseVodId("https://m.twitch.tv/videos/2000000001"), "2000000001");
    assert.equal(parseVodId("https://www.twitch.tv/streamer/videos/2000000001"), "2000000001");
    for (const bad of ["", "abc", "https://www.twitch.tv/streamer", "https://www.twitch.tv/streamer/clip/Abc",
                       "https://evil.com/videos/2000000001", "https://kick.com/x/videos/123", "12345678901234"]) {
      assert.equal(parseVodId(bad), null, bad);
    }
  });

  test("parseDuration reads Helix durations", () => {
    assert.equal(parseDuration("2h10m0s"), 7800);
    assert.equal(parseDuration("45m3s"), 2703);
    assert.equal(parseDuration("59s"), 59);
    assert.equal(parseDuration("nonsense"), 0);
  });

  test("an invalid id is refused before any Twitch call", async () => {
    const tw = fakeTwitch();
    const { res, body } = await call(tw, req("abc"));
    assert.equal(res.status, 400);
    assert.deepEqual(body, { error: "invalid_vod" });
    assert.equal(tw.calls.length, 0);
  });
});

describe("clip windows", () => {
  test("1 h windows over the stream, then up to 7 days after it, never past now", () => {
    const start = Date.parse(STREAM_START);
    const w = clipWindows(start, 7800, NOW);
    assert.equal(w[0][0], start);
    assert.equal(w[1][0] - w[0][0], 3600_000);
    for (let i = 1; i < w.length; i++) assert.equal(w[i][0], w[i - 1][1], "contiguous");
    assert.equal(w.at(-1)[1], NOW);
    const far = clipWindows(start, 7800, start + 30 * 86400_000);
    assert.equal(far.at(-1)[1], start + 7800_000 + 7 * 86400_000);
  });

  test("a very long stream uses wider windows so the request budget holds", () => {
    const w = clipWindows(0, 48 * 3600, 30 * 86400_000);
    assert.ok(w.length <= 40, String(w.length));
  });
});

describe("success", () => {
  test("returns only title, channel, duration, clip total and a 5-minute histogram", async () => {
    const clips = [makeClip(1, 2), makeClip(2, 3), makeClip(3, 61), makeClip(4, 129),
                   makeClip(5, 10, { video_id: "999" }),           // another VOD
                   makeClip(6, 12, { vod_offset: null }),          // not placed in the VOD
                   makeClip(7, 20, { createdAfterS: 2 * 86400 })]; // made two days later
    const tw = fakeTwitch({ clips });
    const { res, body, text } = await call(tw);
    assert.equal(res.status, 200);
    assert.deepEqual(Object.keys(body).sort(), ["channel", "clips", "duration", "histogram", "title"]);
    assert.equal(body.title, "Big stream day");
    assert.equal(body.channel, "Streamer");
    assert.equal(body.duration, 7800);
    assert.equal(body.clips, 5);
    assert.equal(body.histogram.length, Math.ceil(7800 / BIN_S));
    assert.equal(body.histogram[0], 2);  // 2 and 3 min
    assert.equal(body.histogram[4], 1);  // 20 min, clipped later
    assert.equal(body.histogram[12], 1); // 61 min
    assert.equal(body.histogram[25], 1); // 129 min, last bin
    assert.equal(body.histogram.reduce((a, b) => a + b, 0), 5);
    assert.ok(!/clips\.twitch|http|Clip\d/.test(text), "no clip URL, id or link leaks");
    assert.equal(res.headers.get("Access-Control-Allow-Origin"), ORIGIN);
    assert.match(res.headers.get("Cache-Control"), /max-age=900/);
  });

  test("pages through Get Clips and drops the duplicates Helix sends", async () => {
    const clips = Array.from({ length: 250 }, (_, i) => makeClip(i, (i % 50) + 1));
    const tw = fakeTwitch({ clips, duplicateFirstPage: true });
    const { body } = await call(tw);
    assert.equal(body.clips, 250);
  });

  test("stops at 1000 clips", async () => {
    const clips = Array.from({ length: 1300 }, (_, i) => makeClip(i, (i % 120) + 1));
    const tw = fakeTwitch({ clips });
    const { body } = await call(tw);
    assert.equal(body.clips, 1000);
    assert.equal(body.histogram.reduce((a, b) => a + b, 0), 1000);
  });

  test("never makes more Twitch requests than the free-plan budget", async () => {
    const video = makeVideo({ duration: "30h0m0s" });
    const clips = Array.from({ length: 4000 }, (_, i) => makeClip(i, (i % 1700) + 1));
    const tw = fakeTwitch({ video, clips });
    const { res } = await call(tw, req(), { now: Date.parse(STREAM_START) + 20 * 86400_000 });
    assert.equal(res.status, 200);
    assert.ok(tw.calls.length <= 48, String(tw.calls.length));
  });

  test("a VOD is answered from the 15-minute cache, then fetched again", async () => {
    const tw = fakeTwitch({ clips: [makeClip(1, 5)] });
    await call(tw);
    const after = tw.helixCalls();
    await call(tw, req(VOD_ID, { ip: "198.51.100.1" }), { now: NOW + 14 * 60_000 });
    assert.equal(tw.helixCalls(), after);
    await call(tw, req(VOD_ID, { ip: "198.51.100.1" }), { now: NOW + 16 * 60_000 });
    assert.ok(tw.helixCalls() > after);
  });

  test("the app token is reused, and renewed once when Twitch refuses it", async () => {
    const tw = fakeTwitch({ clips: [makeClip(1, 5)], rejectFirstToken: true });
    const first = await call(tw);
    assert.equal(first.res.status, 200);
    assert.equal(tw.tokenCalls(), 2);
    await call(tw, req("2000000002"));
    assert.equal(tw.tokenCalls(), 2);
  });
});

describe("errors", () => {
  test("VOD not found", async () => {
    for (const tw of [fakeTwitch({ video: null }), fakeTwitch({ videoStatus: 404 })]) {
      store = memoryStore();
      const { res, body } = await call(tw);
      assert.equal(res.status, 404);
      assert.deepEqual(body, { error: "vod_not_found" });
    }
  });

  test("subscriber-only VOD", async () => {
    const { res, body } = await call(fakeTwitch({ video: makeVideo({ viewable: "private" }) }));
    assert.equal(res.status, 403);
    assert.deepEqual(body, { error: "subscriber_only" });
  });

  test("Twitch quota reached", async () => {
    for (const tw of [fakeTwitch({ videoStatus: 429 }), fakeTwitch({ clipsStatus: 429 })]) {
      store = memoryStore();
      const { res, body } = await call(tw);
      assert.equal(res.status, 503);
      assert.deepEqual(body, { error: "twitch_quota" });
      assert.ok(Number(res.headers.get("Retry-After")) > 0);
    }
  });

  test("Twitch down or secrets missing", async () => {
    assert.equal((await call(fakeTwitch({ clipsStatus: 500 }))).body.error, "twitch_unavailable");
    store = memoryStore();
    resetTokenForTests();
    assert.equal((await call(fakeTwitch({ tokenStatus: 400 }))).body.error, "twitch_unavailable");
    store = memoryStore();
    const tw = fakeTwitch();
    const { res, body } = await call(tw, req(), { env: { ALLOWED_ORIGINS: ORIGIN } });
    assert.equal(res.status, 500);
    assert.deepEqual(body, { error: "not_configured" });
    assert.equal(tw.calls.length, 0);
  });

  test("errors are never cached as results", async () => {
    await call(fakeTwitch({ clipsStatus: 500 }));
    const { res } = await call(fakeTwitch({ clips: [makeClip(1, 5)] }));
    assert.equal(res.status, 200);
  });
});

describe("CORS and rate limit", () => {
  test("only getunclipped.app may call it", async () => {
    const tw = fakeTwitch();
    const { res, body } = await call(tw, req(VOD_ID, { origin: "https://evil.example" }));
    assert.equal(res.status, 403);
    assert.deepEqual(body, { error: "origin_not_allowed" });
    assert.equal(res.headers.get("Access-Control-Allow-Origin"), null);
    assert.equal((await call(tw, req(VOD_ID, { origin: null }))).res.status, 403);
    assert.equal(tw.calls.length, 0);
  });

  test("preflight", async () => {
    const { res } = await call(fakeTwitch(), req(VOD_ID, { method: "OPTIONS" }));
    assert.equal(res.status, 204);
    assert.equal(res.headers.get("Access-Control-Allow-Origin"), ORIGIN);
    assert.match(res.headers.get("Access-Control-Allow-Methods"), /GET/);
  });

  test("other paths and methods", async () => {
    assert.equal((await call(fakeTwitch(), req(VOD_ID, { path: "/" }))).res.status, 404);
    assert.equal((await call(fakeTwitch(), req(VOD_ID, { method: "POST" }))).res.status, 405);
  });

  test("about 20 requests an hour per IP, other IPs unaffected", async () => {
    const tw = fakeTwitch({ clips: [makeClip(1, 5)] });
    const hour = Math.floor(NOW / 3600_000) * 3600_000;
    for (let i = 0; i < 20; i++) assert.equal((await call(tw, req(), { now: hour + i * 1000 })).res.status, 200, `request ${i + 1}`);
    const blocked = await call(tw, req(), { now: hour + 30_000 });
    assert.equal(blocked.res.status, 429);
    assert.deepEqual(blocked.body, { error: "rate_limited" });
    assert.ok(Number(blocked.res.headers.get("Retry-After")) > 0);
    assert.equal(blocked.res.headers.get("Access-Control-Allow-Origin"), ORIGIN);
    assert.equal((await call(tw, req(VOD_ID, { ip: "198.51.100.9" }), { now: hour + 31_000 })).res.status, 200);
    assert.equal((await call(tw, req(), { now: hour + 3600_000 })).res.status, 200);
  });

  test("the IP is never stored in clear", async () => {
    await call(fakeTwitch({ clips: [makeClip(1, 5)] }));
    assert.ok(![...store.keys()].some((k) => k.includes("203.0.113.7")));
  });
});
