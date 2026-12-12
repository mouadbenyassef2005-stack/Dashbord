(function () {
  'use strict';

  /* Mobile-Navigation */
  var burger = document.querySelector('.burger');
  var mnav = document.getElementById('mobile-nav');
  if (burger && mnav) {
    burger.addEventListener('click', function () {
      var open = mnav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* Sanftes Einblenden */
  var items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* Mehrstufige Formulare */
  document.querySelectorAll('form[data-steps]').forEach(function (form) {
    var steps = Array.prototype.slice.call(form.querySelectorAll('.fstep'));
    var bars = form.querySelectorAll('.progress i');
    var back = form.querySelector('[data-back]');
    var next = form.querySelector('[data-next]');
    var send = form.querySelector('[data-send]');
    var err = form.querySelector('.f-err');
    var done = document.getElementById(form.dataset.done);
    var cur = 0;

    function show(i) {
      cur = i;
      steps.forEach(function (s, n) { s.classList.toggle('on', n === i); });
      bars.forEach(function (b, n) { b.classList.toggle('on', n <= i); });
      back.style.visibility = i === 0 ? 'hidden' : 'visible';
      next.style.display = i === steps.length - 1 ? 'none' : '';
      send.style.display = i === steps.length - 1 ? '' : 'none';
      err.textContent = '';
      var f = steps[i].querySelector('input:not([type=radio]):not([type=checkbox]),textarea');
      if (f && i > 0) f.focus({ preventScroll: true });
    }

    function valid(i) {
      var s = steps[i];
      var req = s.querySelectorAll('[required]');
      var radios = {};
      for (var k = 0; k < req.length; k++) {
        var el = req[k];
        if (el.type === 'radio') { radios[el.name] = radios[el.name] || s.querySelector('input[name="' + el.name + '"]:checked'); continue; }
        if (el.type === 'checkbox') { if (!el.checked) { err.textContent = el.dataset.msg || 'Bitte bestätigen.'; el.focus(); return false; } continue; }
        if (!el.value.trim()) { err.textContent = el.dataset.msg || 'Bitte ausfüllen.'; el.focus(); return false; }
        if (el.type === 'tel' && el.value.replace(/\D/g, '').length < 6) { err.textContent = 'Bitte eine gültige Telefonnummer angeben.'; el.focus(); return false; }
      }
      for (var name in radios) { if (!radios[name]) { err.textContent = 'Bitte eine Auswahl treffen.'; return false; } }
      return true;
    }

    next.addEventListener('click', function () { if (valid(cur)) { show(cur + 1); form.scrollIntoView({ behavior: 'smooth', block: 'start' }); } });
    back.addEventListener('click', function () { show(cur - 1); });

    /* Auswahl-Kacheln springen bei Einzelwahl direkt weiter */
    form.querySelectorAll('.opts[data-auto] input[type=radio]').forEach(function (r) {
      r.addEventListener('change', function () { setTimeout(function () { if (valid(cur)) show(cur + 1); }, 180); });
    });

    show(0);

    /* Vorauswahl aus der URL (?leistung=...) */
    var qs = new URLSearchParams(location.search);
    ['leistung', 'stelle'].forEach(function (p) {
      var v = qs.get(p);
      if (!v) return;
      var r = form.querySelector('input[name="' + p + '"][value="' + v.replace(/"/g, '') + '"]');
      if (r) { r.checked = true; if (cur === 0 && valid(0)) show(1); }
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!valid(cur)) return;
      var data = new FormData(form);
      var lines = [];
      form.querySelectorAll('[data-label]').forEach(function (el) {
        if ((el.type === 'radio' || el.type === 'checkbox') && !el.checked) return;
        var v = el.value;
        if (el.type === 'radio' || el.type === 'checkbox') { var sp = el.parentNode.querySelector('span'); if (sp) v = sp.textContent.trim(); }
        if (!v) return;
        lines.push(el.dataset.label + ': ' + v);
      });
      var body = lines.join('\n');
      var endpoint = form.dataset.endpoint;

      function finish() {
        if (done) { form.style.display = 'none'; done.classList.add('on'); done.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
      }

      if (endpoint) {
        fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(Object.fromEntries(data)) })
          .then(function (r) { if (!r.ok) throw 0; finish(); })
          .catch(function () { err.textContent = 'Senden hat nicht geklappt. Bitte ruf kurz an: 0152 33 73 2885.'; });
      } else {
        /* Vorläufig: E-Mail-Programm öffnen (bis ein Formular-Dienst angebunden ist) */
        var mail = form.dataset.mail;
        var subj = form.dataset.subject;
        location.href = 'mailto:' + mail + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
        finish();
      }
    });

  });
})();
