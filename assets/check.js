// /check/: Twitch VOD clip checker. Sends only the VOD id to the Unclipped Worker; no cookies, nothing stored.
(() => {
  const form = document.getElementById("check-form");
  if (!form) return;
  const input = document.getElementById("vod-link");
  const button = form.querySelector("button[type=submit]");
  const status = document.getElementById("vod-status");
  const result = document.getElementById("result");
  const local = ["localhost", "127.0.0.1"].includes(location.hostname);
  const api = local ? "http://127.0.0.1:8787" : (form.dataset.api || "").replace(/\/+$/, "");
  const BIN_S = 300;

  const MESSAGES = {
    invalid_vod: "This isn’t a Twitch VOD link. Paste a link like twitch.tv/videos/1234567890 (channel and clip links don’t work).",
    vod_not_found: "Twitch can’t find this VOD. It may have been deleted, or the link has a typo.",
    subscriber_only: "This VOD is for subscribers only, so Twitch doesn’t share its details. Try another VOD.",
    twitch_quota: "Twitch’s request limit is reached for now. Try again in a minute.",
    rate_limited: "You’ve checked many VODs this hour. Try again in {minutes}.",
    twitch_unavailable: "Twitch didn’t answer. Try again in a moment.",
    offline: "The checker can’t be reached. Check your connection and try again.",
    unavailable: "The clip checker isn’t available right now. Try again later.",
  };

  // Same rule as the Worker: a bare id, or twitch.tv/videos/<id> (www., m., /<channel>/videos/<id>).
  function vodId(text) {
    const s = text.trim();
    if (/^\d{5,12}$/.test(s)) return s;
    const m = s.match(/^(?:https?:\/\/)?(?:(?:www|m)\.)?twitch\.tv\/(?:[A-Za-z0-9_]+\/)?videos?\/(\d{5,12})(?:[/?#].*)?$/i);
    return m ? m[1] : null;
  }

  const clock = (s) => {
    const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60);
    return `${h}:${String(m).padStart(2, "0")}`;
  };
  const length = (s) => {
    const h = Math.floor(s / 3600), m = Math.round((s % 3600) / 60);
    return h ? `${h} h ${String(m).padStart(2, "0")} min` : `${m} min`;
  };
  const plural = (n, one, many) => `${n.toLocaleString("en-US")} ${n === 1 ? one : many}`;

  function say(text, isError) {
    status.textContent = text;
    status.classList.toggle("check-error", Boolean(isError));
    input.setAttribute("aria-invalid", isError ? "true" : "false");
  }

  function render(data) {
    const bins = data.histogram;
    const max = Math.max(1, ...bins);
    const capped = data.clips >= 1000;
    document.getElementById("r-title").textContent = data.title || "Untitled VOD";
    document.getElementById("r-channel").textContent = data.channel;
    document.getElementById("r-duration").textContent = length(data.duration);
    const count = capped ? "1,000+" : data.clips.toLocaleString("en-US");
    const heading = document.getElementById("result-title");
    heading.textContent = `${count} Twitch ${data.clips === 1 ? "clip" : "clips"} found on this stream`;

    const map = document.getElementById("r-heatmap");
    map.replaceChildren();
    map.style.setProperty("--bins", bins.length);
    let busiest = 0;
    bins.forEach((n, i) => {
      const cell = document.createElement("span");
      cell.className = "h" + (n ? Math.max(1, Math.ceil((n / max) * 4)) : 0);
      const end = Math.min(data.duration, (i + 1) * BIN_S);
      cell.title = `${clock(i * BIN_S)}–${clock(end)} · ${plural(n, "clip", "clips")}`;
      map.appendChild(cell);
      if (n > bins[busiest]) busiest = i;
    });
    map.setAttribute("aria-label", data.clips
      ? `Clips per 5 minutes over ${length(data.duration)}. The busiest stretch is ${clock(busiest * BIN_S)} to ${clock(Math.min(data.duration, (busiest + 1) * BIN_S))} with ${plural(bins[busiest], "clip", "clips")}.`
      : `No Twitch clips over ${length(data.duration)}.`);

    const axis = document.getElementById("r-axis");
    axis.replaceChildren();
    const hours = data.duration / 3600;
    const step = hours <= 1 ? 0.25 : hours <= 8 ? 1 : hours <= 16 ? 2 : 4;
    for (let h = 0; h <= hours + 1e-9; h += step) {
      const li = document.createElement("li");
      li.textContent = clock(h * 3600);
      const x = (h * 3600 / data.duration) * 100;
      li.style.setProperty("--x", `${x}%`);
      if (x > 92) li.style.transform = "translateX(-100%)"; // keep the last label inside the map
      axis.appendChild(li);
    }

    const empty = bins.filter((n) => n === 0).length;
    document.getElementById("r-quiet").textContent = data.clips === 0
      ? "This stream has no Twitch clips yet."
      : `${plural(empty, "five-minute stretch", "five-minute stretches")} of ${bins.length} have no Twitch clips yet.`;
    result.hidden = false;
    heading.focus({ preventScroll: true });
    result.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const id = vodId(input.value);
    result.hidden = true; // never leave the previous VOD's answer next to a new error
    if (!id) { say(MESSAGES.invalid_vod, true); input.focus(); return; }
    if (!api) { say(MESSAGES.unavailable, true); return; }
    button.disabled = true;
    button.textContent = "Checking…";
    say("Asking Twitch for the clips of this VOD. This can take a few seconds.");
    try {
      const res = await fetch(`${api}/vod/${id}`, { credentials: "omit", referrerPolicy: "no-referrer" });
      const data = await res.json().catch(() => ({}));
      if (res.ok && Array.isArray(data.histogram)) {
        say("");
        render(data);
      } else {
        const wait = Number(res.headers.get("Retry-After")) || 3600;
        const minutes = plural(Math.max(1, Math.ceil(wait / 60)), "minute", "minutes");
        say((MESSAGES[data.error] || MESSAGES.unavailable).replace("{minutes}", minutes), true);
      }
    } catch (e) {
      say(MESSAGES.offline, true);
    } finally {
      button.disabled = false;
      button.textContent = "Check clips";
    }
  });
})();
