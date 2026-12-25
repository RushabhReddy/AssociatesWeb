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
  }

  /* Forms: submit to Loops in the background, show a thank-you in place
     (newsletter) or go to the thank-you page (contact). A form without a
     Loops endpoint falls back to a normal POST to FormSubmit. */
  document.querySelectorAll("form[data-loops]").forEach(function (form) {
    var url = form.getAttribute("data-loops");
    if (!url) return;
    var status = form.parentNode.querySelector(".form__status") || form.querySelector(".form__status");
    var btn = form.querySelector('[type="submit"]');
    function say(msg, isError) {
      if (!status) return;
      status.textContent = msg;
      status.classList.toggle("form__status--error", !!isError);
      status.hidden = false;
    }
    function notifyInbox(fields) {
      var inbox = form.getAttribute("data-notify");
      if (!inbox) return;
      var copy = {};
      Object.keys(fields).forEach(function (k) { copy[k] = fields[k]; });
      copy._subject = (form.querySelector('[name="_subject"]') || {}).value || "Website enquiry";
      copy._template = "table";
      return fetch("https://formsubmit.co/ajax/" + inbox, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(copy)
      }).catch(function () {});
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var honey = form.querySelector('[name="_honey"]');
      if (honey && honey.value) return;
      var fields = {};
      new FormData(form).forEach(function (v, k) { if (k.charAt(0) !== "_") fields[k] = v; });
      var body = new URLSearchParams(fields);
      body.append("userGroup", form.getAttribute("data-group") || "");
      var label = btn ? btn.textContent : "";
      if (btn) { btn.disabled = true; btn.textContent = "Sending\u2026"; }
      if (status) status.hidden = true;
      fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: body.toString()
      }).then(function (r) { return r.json(); }).then(function (res) {
        var ok = res && (res.success === true || /already/i.test(res.message || ""));
        if (!ok) throw new Error((res && res.message) || "Request failed");
        var next = form.getAttribute("data-next");
        var after = function () {
          if (next) { location.href = next; return; }
          form.reset();
          say(form.getAttribute("data-done") || "Thank you, you're on the list.");
          if (btn) { btn.disabled = false; btn.textContent = label; }
        };
        var p = notifyInbox(fields);
        if (p) { p.then(after, after); } else { after(); }
      }).catch(function () {
        say("Sorry, that didn't go through. Please try again, or WhatsApp us on 9168 606060.", true);
        if (btn) { btn.disabled = false; btn.textContent = label; }
      });
    });
  });

  /* Process tabs with auto-advance */
  var process = document.querySelector(".process");
  if (process) {
    var tabs = process.querySelectorAll(".process__tab");
    var panels = process.querySelectorAll(".process__panel");
    var idx = 0, timer = null, interval = 4000;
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
