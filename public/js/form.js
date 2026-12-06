document.querySelectorAll('form.form').forEach(function (f) {
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var s = f.querySelector('.status'), b = f.querySelector('button');
    b.disabled = true;
    fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw 0;
        s.textContent = f.dataset.ok; f.reset();
        if (window.ym) try { ym(window.YM_ID, 'reachGoal', 'lead'); } catch (x) {}
        if (window.gtag) gtag('event', 'generate_lead');
      })
      .catch(function () { s.textContent = f.dataset.err; })
      .finally(function () { b.disabled = false; });
  });
});

document.querySelectorAll('[data-about]').forEach(function (el) {
  fetch(el.dataset.about).then(function (r) { return r.json(); })
    .then(function (d) { el.innerHTML = d.html; }).catch(function () {});
});

(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var els = document.querySelectorAll('.sec-head, .svc a.item, .path, .fmt, .case, .pkg, .check li, details, .seo-text .wrap, .about, .form');
  els.forEach(function (el, i) { el.classList.add('reveal'); el.style.transitionDelay = (i % 4) * 0.08 + 's'; });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  els.forEach(function (el) { io.observe(el); });
  document.querySelectorAll('.stats b').forEach(function (b) {
    var m = b.textContent.match(/^(\d+)(\+?)$/); if (!m) return;
    var n = +m[1], t0 = null; b.textContent = '0' + m[2];
    setTimeout(function () {
      requestAnimationFrame(function step(t) {
        t0 = t0 || t; var p = Math.min((t - t0) / 1400, 1);
        b.textContent = Math.round(n * (1 - Math.pow(1 - p, 3))) + m[2];
        if (p < 1) requestAnimationFrame(step);
      });
    }, 700);
  });
})();
