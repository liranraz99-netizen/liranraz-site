(function () {
  "use strict";
  var d = document;
  d.documentElement.classList.remove("no-js");
  var me = d.currentScript || d.querySelector('script[src*="assets/js/site.js"]');
  var BASE = me ? me.src.replace(/assets\/js\/site\.js.*$/, "") : "/";

  /* legacy URLs: ?p=ID / ?page_id=ID on the home page, and unknown paths on the 404 page */
  function go(target) { if (target) { location.replace(BASE + target.replace(/^\//, "")); return true; } return false; }
  try {
    var q = new URLSearchParams(location.search);
    var id = q.get("p") || q.get("page_id");
    if (id && window.LEGACY_Q) { go(window.LEGACY_Q[id] || "/"); }
    if (d.body.classList.contains("is-404") && window.LEGACY_MAP) {
      var basePath = new URL(BASE).pathname;
      var p = decodeURIComponent(location.pathname);
      if (p.indexOf(basePath) === 0) p = "/" + p.slice(basePath.length);
      p = p.replace(/\/+$/, "").replace(/\/index\.html$/, "");
      var hit = window.LEGACY_MAP[p];
      if (!hit) {
        if (/\/feed$|\.xml$|atom/.test(p)) hit = "/feed.xml";
        else if (/^\/(wp-|category|tag|author|page)/.test(p)) hit = "/";
        else if (/^\/articles\//.test(p)) hit = "/articles/";
        else if (/^\/en\//.test(p)) hit = "/en/";
        else if (/^\/de\//.test(p)) hit = "/de/";
      }
      if (hit) go(hit);
    }
  } catch (e) { /* older browsers: the visible links on the page still work */ }

  /* mobile navigation */
  var btn = d.querySelector(".nav-toggle"), nav = d.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("open", !open);
    });
    d.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.focus();
      }
    });
  }

  /* contact form: validation + AJAX submit to FormSubmit */
  var f = d.getElementById("contact-form");
  if (!f) return;
  var st = f.querySelector(".fstatus");
  function fieldOk(el) {
    var ok = el.type === "checkbox" ? el.checked : (el.value.trim() !== "" && (el.type !== "email" || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim())));
    var err = d.getElementById(el.getAttribute("aria-describedby"));
    el.setAttribute("aria-invalid", ok ? "false" : "true");
    if (err) err.hidden = ok;
    return ok;
  }
  var req = f.querySelectorAll("[required]");
  Array.prototype.forEach.call(req, function (el) {
    el.addEventListener("blur", function () { if (el.value || el.type === "checkbox") fieldOk(el); });
  });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var first = null;
    Array.prototype.forEach.call(req, function (el) { if (!fieldOk(el) && !first) first = el; });
    if (first) { first.focus(); return; }
    if (f.querySelector('[name="_honey"]').value) return;
    var b = f.querySelector('button[type="submit"]');
    b.disabled = true; st.className = "fstatus"; st.textContent = "…";
    var data = {};
    new FormData(f).forEach(function (v, k) { data[k] = v; });
    data.page = location.href;
    fetch(f.getAttribute("data-endpoint"), {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(data)
    }).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        var good = res.ok && (res.j.success === true || res.j.success === "true");
        st.textContent = good ? f.getAttribute("data-ok") : f.getAttribute("data-err");
        st.className = "fstatus " + (good ? "ok" : "bad");
        if (good) f.reset();
      })
      .catch(function () { st.textContent = f.getAttribute("data-err"); st.className = "fstatus bad"; })
      .then(function () { b.disabled = false; });
  });
})();

/* qa:video facade */
(function(){document.querySelectorAll('.yt-facade').forEach(function(w){var b=w.querySelector('.yt-play');if(!b)return;b.addEventListener('click',function(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+w.getAttribute('data-yt')+'?autoplay=1&rel=0';f.title=w.getAttribute('data-title')||'Video';f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';f.setAttribute('allowfullscreen','');f.setAttribute('referrerpolicy','strict-origin-when-cross-origin');w.innerHTML='';w.appendChild(f);f.focus();});});})();

/* qa:mobile-cta */
(function(){if(document.querySelector('.qa-mbar'))return;var lang=(document.documentElement.lang||'');var nonHebrew=lang.indexOf('en')===0||lang.indexOf('de')===0;var isEn=lang.indexOf('en')===0;var isDe=lang.indexOf('de')===0;var n=document.createElement('nav');n.className='qa-mbar';n.setAttribute('aria-label',nonHebrew?(isEn?'Quick contact':'Schnellkontakt'):'Quick contact');n.innerHTML='<a class="qa-mbar-main" href="tel:+97236022210"><span>'+(isEn?'Call':isDe?'Anrufen':'Call')+'</span>&nbsp;<span dir="ltr">+972-3-6022210</span></a><a href="'+(isEn?'/en/contact/':isDe?'/de/contact/':'/contact/')+'">'+(isEn?'Contact':isDe?'Kontakt aufnehmen':'Contact')+'</a>';document.body.appendChild(n);document.body.classList.add('has-qa-mbar');})();
