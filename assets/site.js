// Unclipped site: hero loop, 40 s demo dialog, phone / non-Windows download blocks, sticky bar after the hero.
(() => {
  const root = document.documentElement;

  // Copy link (phones, Mac, Linux): copies the site address; the confirmation is read out by screen readers.
  document.querySelectorAll(".copy-link").forEach((button) => {
    button.addEventListener("click", async () => {
      const link = button.dataset.link;
      let ok = false;
      try {
        await navigator.clipboard.writeText(link);
        ok = true;
      } catch (e) {
        const field = document.createElement("textarea");
        field.value = link;
        field.setAttribute("readonly", "");
        field.style.position = "absolute";
        field.style.left = "-9999px";
        document.body.appendChild(field);
        field.select();
        try { ok = document.execCommand("copy"); } catch (e2) { ok = false; }
        field.remove();
      }
      const box = button.closest(".cta-other") || button.closest(".cta");
      const status = box && box.querySelector(".copy-status");
      const text = ok ? button.dataset.done + ": " + link : link;
      if (status) status.textContent = text;
      const label = button.textContent;
      button.textContent = ok ? button.dataset.done : link;
      setTimeout(() => { button.textContent = label; }, 2500);
    });
  });

  // Sticky download bar (phones): shown once the hero has scrolled away.
  const hero = document.querySelector(".hero");
  const sticky = document.querySelector(".sticky-cta");
  if (hero && sticky && "IntersectionObserver" in window) {
    new IntersectionObserver((entries) => {
      const show = !entries[0].isIntersecting;
      root.classList.toggle("show-sticky", show);
      sticky.setAttribute("aria-hidden", show ? "false" : "true");
      sticky.querySelectorAll("a, button").forEach((el) => { el.tabIndex = show ? 0 : -1; });
    }).observe(hero);
  }

  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = navigator.connection && navigator.connection.saveData;

  // Hero loop: the poster shows until the video is allowed and loaded.
  const loop = document.querySelector(".hero-loop");
  const toggle = document.querySelector(".loop-toggle");
  const startLoop = () => {
    loop.querySelectorAll("source[data-src]").forEach((s) => { s.src = s.dataset.src; });
    loop.load();
    const started = loop.play();
    if (started) started.catch(() => {});
  };
  if (loop && !reduce && !saveData) {
    // the poster shows first; the loop starts once the page has loaded, so it never slows the first paint
    if (document.readyState === "complete") setTimeout(startLoop, 600);
    else window.addEventListener("load", () => setTimeout(startLoop, 600), { once: true });
    if (toggle) {
      toggle.hidden = false;
      toggle.addEventListener("click", () => {
        if (loop.paused) {
          loop.play();
          toggle.textContent = "Pause";
          toggle.setAttribute("aria-pressed", "false");
        } else {
          loop.pause();
          toggle.textContent = "Play";
          toggle.setAttribute("aria-pressed", "true");
        }
      });
    }
  } else if (loop) {
    loop.removeAttribute("autoplay");
  }

  // Demo dialog: the video loads on the first click only. Without dialog support, the link opens the MP4.
  const dialog = document.getElementById("demo-dialog");
  if (!dialog || typeof dialog.showModal !== "function") return;
  const demo = dialog.querySelector("video");
  document.querySelectorAll("[data-demo]").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      if (!demo.getAttribute("src")) demo.src = demo.dataset.src;
      dialog.showModal();
      const played = demo.play();
      if (played) played.catch(() => {});
    });
  });
  dialog.querySelector(".dialog-close").addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (event) => { if (event.target === dialog) dialog.close(); });
  dialog.addEventListener("close", () => demo.pause());
})();
