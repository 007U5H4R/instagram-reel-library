"use strict";
/* Lenis smooth scroll for the public dashboard (docs/ only).
   Library: official Lenis 1.3.32, pinned exactly, loaded from unpkg in
   index.html (UMD build, exposes window.Lenis) with its recommended CSS.
   This wrapper only configures it; if the CDN is unreachable, or the user
   prefers reduced motion, the page keeps plain native scrolling. */
(function () {
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var lenis = null;
  var rafId = null;

  function raf(time) {
    if (!lenis) return;
    lenis.raf(time);
    rafId = window.requestAnimationFrame(raf);
  }

  function start() {
    if (lenis || reducedMotion.matches || typeof window.Lenis !== "function") return;
    lenis = new window.Lenis({
      autoRaf: false, // we drive one explicit rAF loop below (see raf/teardown)
      smoothWheel: true,
      syncTouch: false, // native touch scrolling: smoothing it fights the
      // browser's own momentum and janks on phones, especially iOS
      lerp: 0.1,
      wheelMultiplier: 1,
      anchors: { offset: -12 }, // tab / in-page anchor links via lenis.scrollTo
      stopInertiaOnNavigate: true,
      // Nested scrollers opt out with data-lenis-prevent (the heatmap);
      // allowNestedScroll would scan the DOM tree on every scroll event.
      allowNestedScroll: false,
      respectReducedMotion: true, // belt and braces: start() already gates on it
    });
    rafId = window.requestAnimationFrame(raf);
  }

  function teardown() {
    if (rafId !== null) window.cancelAnimationFrame(rafId);
    rafId = null;
    if (lenis) lenis.destroy();
    lenis = null;
  }

  /* Programmatic navigation for app.js (KPI / chart / leaderboard jumps).
     Falls back to native scrolling when Lenis is off (reduced motion or
     CDN failure), instant under reduced motion. */
  function scrollToEl(el) {
    if (!el) return;
    if (lenis && !reducedMotion.matches) {
      lenis.scrollTo(el, { offset: -12 });
    } else {
      el.scrollIntoView({ behavior: reducedMotion.matches ? "auto" : "smooth", block: "start" });
    }
  }

  window.ReelScroll = {
    to: scrollToEl,
    destroy: teardown,
    isActive: function () { return lenis !== null; },
  };

  // Honour a live change of the OS setting, not just the one at page load.
  if (typeof reducedMotion.addEventListener === "function") {
    reducedMotion.addEventListener("change", function (event) {
      if (event.matches) teardown();
      else start();
    });
  }

  start();
})();
