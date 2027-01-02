"use strict";
/* Retro background-music toggle.
 *
 * OFF by default and never autoplays: the audio asset is fetched only on the
 * first tap of the toggle. The track ships as base64 text
 * (assets/library-music.b64.txt, ~2.9 MB) because the GitHub connector used
 * to publish this repo pushes UTF-8 text only, so a binary .mp3 cannot be
 * committed through it. On first tap we fetch that text, decode it to a
 * Blob and play it on loop. Nothing audio-related is in the initial page.
 *
 * The on/off preference is remembered in localStorage, but a remembered
 * "on" only changes the label to "tap to resume" — playback still waits for
 * an explicit tap (autoplay policies aside, surprise audio is rude).
 */
(function () {
  var ASSET_URL = "assets/library-music.b64.txt?v=retro-music-1";
  var PREF_KEY = "reel-library-music";
  var VOLUME = 0.5;

  function decodeBase64(text) {
    var clean = String(text).replace(/\s+/g, "");
    var binary = atob(clean);
    var bytes = new Uint8Array(binary.length);
    for (var i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
    return bytes;
  }

  function readPref() {
    try { return window.localStorage.getItem(PREF_KEY); } catch (e) { return null; }
  }
  function savePref(value) {
    try { window.localStorage.setItem(PREF_KEY, value); } catch (e) { /* private mode etc. */ }
  }

  function init() {
    var btn = document.getElementById("music-toggle");
    if (!btn) return;
    var label = document.getElementById("music-label");
    var audio = null;      // created lazily on first tap
    var loading = false;   // asset fetch in flight
    var playing = false;

    function render() {
      btn.setAttribute("aria-pressed", playing ? "true" : "false");
      btn.setAttribute("aria-busy", loading ? "true" : "false");
      btn.setAttribute("aria-label",
        playing ? "Pause background music" : "Play background music");
      if (label) {
        label.textContent = loading ? "LOADING…"
          : playing ? "MUSIC ON"
          : readPref() === "on" ? "MUSIC: TAP TO RESUME"
          : "MUSIC OFF";
      }
    }

    function ensureAudio() {
      if (audio) return Promise.resolve(audio);
      loading = true;
      render();
      return fetch(ASSET_URL)
        .then(function (r) {
          if (!r.ok) throw new Error("music asset: HTTP " + r.status);
          return r.text();
        })
        .then(function (text) {
          var blob = new Blob([decodeBase64(text)], { type: "audio/mpeg" });
          audio = new Audio(URL.createObjectURL(blob));
          audio.loop = true;
          audio.volume = VOLUME;
          audio.preload = "auto";
          return audio;
        })
        .finally(function () { loading = false; });
    }

    btn.addEventListener("click", function () {
      if (loading) return;
      if (playing && audio) {
        audio.pause();
        playing = false;
        savePref("off");
        render();
        return;
      }
      ensureAudio()
        .then(function (a) { return a.play(); })
        .then(function () {
          playing = true;
          savePref("on");
          render();
        })
        .catch(function (err) {
          playing = false;
          render();
          if (label) label.textContent = "MUSIC OFF";
          btn.title = "Couldn't start music: " + err.message;
        });
    });

    render(); // reflects a remembered "on" as tap-to-resume; fetches nothing
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", init);
    } else {
      init();
    }
  }

  // Exposed for the Node logic test; unused in the browser.
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { decodeBase64: decodeBase64, init: init };
  }
})();
