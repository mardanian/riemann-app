/* Riemann site helpers. Runs on every page, including after instant
   navigation (document$ is the theme's page-load observable). */
(function () {
  function setup() {
    // Contact address: stored in data-e as 4-character chunks, each chunk's
    // character codes reversed, so no readable address is in the HTML or JS.
    // Without JS the "email: enable JavaScript to view" text stays.
    document.querySelectorAll(".em[data-e]").forEach(function (e) {
      var a = JSON.parse(e.getAttribute("data-e")).map(function (k) {
        return k.slice().reverse().map(function (n) {
          return String.fromCharCode(n);
        }).join("");
      }).join("");
      var l = document.createElement("a");
      l.href = "mai" + "lto:" + a;
      l.textContent = a;
      e.replaceWith(l);
    });
    // Maths: render $...$ / $$...$$ kept by pymdownx.arithmatex (generic mode).
    if (window.katex) {
      document.querySelectorAll(".arithmatex").forEach(function (el) {
        if (el.dataset.done) return;
        var tex = el.textContent.trim();
        var display = el.tagName === "DIV";
        tex = tex.replace(/^\\\(|\\\)$/g, "").replace(/^\\\[|\\\]$/g, "");
        try {
          katex.render(tex, el, { displayMode: display, throwOnError: false });
          el.dataset.done = "1";
        } catch (err) { /* leave the TeX source visible */ }
      });
    }
    // Animations. Pages arrive by instant navigation (innerHTML), and then
    // Safari ignores the muted/autoplay attributes, so set the properties
    // and start playback ourselves. When the browser still refuses (iOS Low
    // Power Mode) or the reader asks for reduced motion, show a play button:
    // tapping a video plays or pauses it.
    var reduce = window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    document.querySelectorAll("video").forEach(function (v) {
      if (v.dataset.ready) return;
      v.dataset.ready = "1";
      v.muted = true;
      v.defaultMuted = true;
      v.playsInline = true;
      v.setAttribute("playsinline", "");
      v.loop = true;
      var wrap = document.createElement("span");
      wrap.className = "video-wrap";
      v.parentNode.insertBefore(wrap, v);
      wrap.appendChild(v);
      var btn = document.createElement("button");
      btn.className = "video-play";
      btn.type = "button";
      btn.setAttribute("aria-label", "Play animation");
      btn.textContent = "▶";
      wrap.appendChild(btn);
      function show(paused) { wrap.classList.toggle("paused", paused); }
      function play() {
        var p = v.play();
        if (p && p.catch) p.then(function () { show(false); }, function () { show(true); });
        else show(false);
      }
      wrap.addEventListener("click", function () {
        if (v.paused) play(); else { v.pause(); show(true); }
      });
      if (reduce) {
        v.removeAttribute("autoplay");
        v.pause();
        show(true);
      } else {
        play();
      }
    });
  }
  if (window.document$ && window.document$.subscribe) {
    window.document$.subscribe(setup);
  } else if (document.readyState !== "loading") {
    setup();
  } else {
    document.addEventListener("DOMContentLoaded", setup);
  }
})();
