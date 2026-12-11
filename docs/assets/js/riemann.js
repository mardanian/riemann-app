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
    // Animations: no autoplay for people who ask for reduced motion.
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      document.querySelectorAll("video[autoplay]").forEach(function (v) {
        v.pause();
        v.removeAttribute("autoplay");
      });
    }
  }
  if (window.document$ && window.document$.subscribe) {
    window.document$.subscribe(setup);
  } else if (document.readyState !== "loading") {
    setup();
  } else {
    document.addEventListener("DOMContentLoaded", setup);
  }
})();
