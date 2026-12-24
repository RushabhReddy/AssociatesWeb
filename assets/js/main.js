/* Pratik Gujrathi & Associates — site behaviour (no dependencies) */
(function () {
  "use strict";

  /* Mobile navigation */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* Active nav link */
  var path = location.pathname.replace(/\/$/, "") || "/";
  document.querySelectorAll(".nav a").forEach(function (a) {
    var href = a.getAttribute("href").replace(/\/$/, "") || "/";
    if (href === path || (href !== "/" && path.indexOf(href) === 0)) a.classList.add("is-active");
  });

  /* Count-up stats */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var nums = document.querySelectorAll("[data-count]");
  if (nums.length && "IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        var el = e.target, end = parseInt(el.getAttribute("data-count"), 10), suffix = el.getAttribute("data-suffix") || "";
        var start = null, dur = 1400;
        function step(ts) {
          if (!start) start = ts;
          var p = Math.min((ts - start) / dur, 1);
          var eased = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(end * eased) + suffix;
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.4 });
    nums.forEach(function (n) { io.observe(n); });
    /* Safety net: show final values even if the observer never fires. */
    setTimeout(function () {
      nums.forEach(function (n) {
        if (n.textContent === "0" + (n.getAttribute("data-suffix") || "")) {
          n.textContent = n.getAttribute("data-count") + (n.getAttribute("data-suffix") || "");
          io.unobserve(n);
        }
      });
    }, 8000);
  } else {
    nums.forEach(function (n) { n.textContent = n.getAttribute("data-count") + (n.getAttribute("data-suffix") || ""); });
  }

  /* Process tabs with auto-advance */
  var process = document.querySelector(".process");
  if (process) {
    var tabs = process.querySelectorAll(".process__tab");
    var panels = process.querySelectorAll(".process__panel");
    var idx = 0, timer = null, interval = 6000;
    process.style.setProperty("--tab-ms", interval + "ms");
    function show(i) {
      idx = i;
      tabs.forEach(function (t, k) {
        t.classList.toggle("is-active", k === i);
        t.setAttribute("aria-selected", k === i ? "true" : "false");
      });
      panels.forEach(function (p, k) { p.classList.toggle("is-active", k === i); });
    }
    function schedule() {
      clearTimeout(timer);
      if (reduce) return;
      timer = setTimeout(function () { show((idx + 1) % tabs.length); schedule(); }, interval);
    }
    tabs.forEach(function (t, k) {
      t.addEventListener("click", function () { show(k); schedule(); });
    });
    show(0);
    if ("IntersectionObserver" in window) {
      var pio = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) schedule(); else clearTimeout(timer); });
      }, { threshold: 0.3 });
      pio.observe(process);
    } else {
      schedule();
    }
  }

  /* FAQ accordion */
  document.querySelectorAll(".faq__item").forEach(function (item) {
    var q = item.querySelector(".faq__q");
    q.addEventListener("click", function () {
      var open = item.classList.toggle("is-open");
      q.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  /* Footer year */
  var y = document.querySelector("[data-year]");
  if (y) y.textContent = new Date().getFullYear();
})();
