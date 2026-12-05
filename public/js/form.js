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
