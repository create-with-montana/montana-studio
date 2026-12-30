// Inquiry form: sends through Web3Forms (which emails each inquiry to the studio),
// then opens the thank-you page. Without JS it posts normally and Web3Forms redirects.
(function () {
  var form = document.querySelector('.inquiry-form');
  if (!form || !window.fetch) return;
  var note = form.querySelector('.form-note'), button = form.querySelector('button'), label = button.textContent;

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    // The subject line says which form it is and who wrote, e.g. "[OPERATIONS] New inquiry from Jane Doe"
    var subject = form.elements.subject, chosen = form.querySelectorAll('input[data-tag]:checked'), who = form.elements.name || form.elements.couple;
    subject.value = '[' + [].map.call(chosen.length ? chosen : [subject], function (x) { return x.getAttribute('data-tag'); }).join(' + ') + '] New inquiry from ' + who.value.trim();
    button.disabled = true; button.textContent = 'Sending…'; note.textContent = '';
    var stop = window.AbortController ? new AbortController() : null, wait = setTimeout(function () { if (stop) stop.abort(); }, 20000);
    // Several ticked studios share one field name, so join them rather than keep only the last
    var data = {};
    new FormData(form).forEach(function (v, k) { k = k.replace('[]', ''); if (k !== 'redirect' && v) data[k] = data[k] ? data[k] + ', ' + v : v; });
    fetch(form.action, {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data), signal: stop ? stop.signal : undefined
    }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) {
        if (String(d.success) !== 'true') throw new Error(d.message || '');
        window.location.href = '/thank-you';
      })
      .catch(function (err) {
        // The browser blocked the background send, so nothing went out: post the page normally instead
        if (err.name === 'TypeError' && navigator.onLine) { form.submit(); return; }
        note.textContent = 'That did not go through. Please try again, or use the email address at the foot of this page.';
      })
      .finally(function () { clearTimeout(wait); button.disabled = false; button.textContent = label; });
  });
})();
