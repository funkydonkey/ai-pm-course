/**
 * AI PM Course — Client-side logic
 *
 * Works on both the landing page and individual module pages.
 * - Landing: shows completion status on cards, updates progress bar
 * - Module page: handles checkbox, persists to localStorage
 */

(function () {
  "use strict";

  var STORAGE_KEY = "ai-pm-course-progress";
  var TOTAL_MODULES = 9;

  function loadProgress() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return new Set();
      var parsed = JSON.parse(raw);
      return new Set(Array.isArray(parsed) ? parsed : []);
    } catch (e) {
      return new Set();
    }
  }

  function saveProgress(set) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(Array.from(set)));
    } catch (e) {}
  }

  function updateProgressUI(set) {
    var count = set.size;
    var pct = Math.round((count / TOTAL_MODULES) * 100);
    var bar = document.getElementById("progress-bar");
    var value = document.getElementById("progress-value");
    if (bar) bar.style.width = pct + "%";
    if (value) value.textContent = count + " из " + TOTAL_MODULES;
  }

  function initLanding(completed) {
    for (var i = 1; i <= TOTAL_MODULES; i++) {
      var statusEl = document.getElementById("status-" + i);
      if (statusEl && completed.has(String(i))) {
        statusEl.textContent = "Выполнено \u2713";
        statusEl.classList.add("status-done");
      }
    }
  }

  function initModulePage(completed) {
    var checkboxes = document.querySelectorAll(".module-checkbox");
    checkboxes.forEach(function (cb) {
      var id = cb.getAttribute("data-module");
      if (completed.has(id)) cb.checked = true;

      cb.addEventListener("change", function () {
        var current = loadProgress();
        if (cb.checked) {
          current.add(id);
        } else {
          current.delete(id);
        }
        saveProgress(current);
      });
    });
  }

  function init() {
    var completed = loadProgress();
    updateProgressUI(completed);

    if (document.querySelector(".module-card-link")) {
      initLanding(completed);
    }
    if (document.querySelector(".module-page")) {
      initModulePage(completed);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
