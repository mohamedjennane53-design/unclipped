// Local test server: the real Worker code with a fake Twitch, on http://127.0.0.1:8787. No network, no keys.
//   node dev/mock-server.js          then serve the site:  python -m http.server 8000  (repo root)
//   and open http://127.0.0.1:8000/check/ (the page uses this server when it runs on localhost).
// VOD ids: 2000000001 = 4 h stream with clips, 2000000002 = no clips, 2000000403 = subscriber-only,
//          2000000429 = Twitch quota reached, anything else = not found.
import http from "node:http";

import { handle, memoryStore } from "../src/index.js";
import { fakeTwitch, makeClip, makeVideo, VOD_ID } from "../test/fake-twitch.js";

const PORT = 8787;
const env = { TWITCH_CLIENT_ID: "local-id", TWITCH_CLIENT_SECRET: "local-secret",
              ALLOWED_ORIGINS: "http://127.0.0.1:8000,http://localhost:8000" };
const store = memoryStore();

// A believable spread: clusters around a few peaks, quiet stretches in between.
const peaks = [[14, 9], [52, 30], [95, 6], [131, 44], [170, 12], [214, 21]];
const clips = [];
let n = 0;
for (const [minute, count] of peaks) {
  for (let i = 0; i < count; i++) clips.push(makeClip(n++, minute + ((i * 7) % 9) - 3, { createdAfterS: 20 + (i % 5) * 3600 }));
}

function twitchFor(id) {
  if (id === VOD_ID) return fakeTwitch({ video: makeVideo({ duration: "4h2m10s", title: "Ranked grind + viewer games" }), clips });
  if (id === "2000000002") return fakeTwitch({ video: makeVideo({ id, duration: "1h20m0s" }), clips: [] });
  if (id === "2000000403") return fakeTwitch({ video: makeVideo({ id, viewable: "private" }) });
  if (id === "2000000429") return fakeTwitch({ videoStatus: 429 });
  return fakeTwitch({ video: null });
}

http.createServer(async (req, res) => {
  const id = (req.url.match(/^\/vod\/(\d+)/) || [])[1] || "";
  const request = new Request(`http://127.0.0.1:${PORT}${req.url}`,
    { method: req.method, headers: { ...req.headers, "CF-Connecting-IP": req.socket.remoteAddress } });
  await new Promise((r) => setTimeout(r, 600)); // feel the loading state
  const out = await handle(request, env, { fetch: twitchFor(id).fetch, store, now: () => Date.now() });
  res.writeHead(out.status, Object.fromEntries(out.headers));
  res.end(Buffer.from(await out.arrayBuffer()));
  console.log(req.method, req.url, out.status);
}).listen(PORT, "127.0.0.1", () => console.log(`mock Worker on http://127.0.0.1:${PORT}`));
