// Inquiry form: sends through FormSubmit (which emails each inquiry to
// montana@createwithmontana.com), then opens the thank-you page. Without JS, or
// before the form is activated, it posts normally and FormSubmit redirects (_next).
(function () {
  var form = document.querySelector('.inquiry-form');
  if (!form || !window.fetch) return;
  var note = form.querySelector('.form-note'), button = form.querySelector('button'), label = button.textContent;

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    // The hidden spam trap can be filled by a real visitor's autofill, so it never blocks them:
    // empty it here. Bots that post without running this script are still caught by FormSubmit.
    form.elements._honey.value = '';
    // The subject line says which form it is and who wrote, e.g. "[OPERATIONS] New inquiry from Jane Doe"
    var subject = form.elements._subject, chosen = form.querySelectorAll('input[data-tag]:checked'), who = form.elements.name || form.elements.couple;
    subject.value = '[' + [].map.call(chosen.length ? chosen : [subject], function (x) { return x.getAttribute('data-tag'); }).join(' + ') + '] New inquiry from ' + who.value.trim();
    button.disabled = true; button.textContent = 'Sending…'; note.textContent = '';
    var stop = window.AbortController ? new AbortController() : null, wait = setTimeout(function () { if (stop) stop.abort(); }, 20000);
    fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
      method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form), signal: stop ? stop.signal : undefined
    }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) {
        if (String(d.success) !== 'true') throw new Error(d.message || '');
        window.location.href = '/thank-you';
      })
      .catch(function (err) {
        // Until the form is activated, FormSubmit wants one normal (non-AJAX) send, which
        // shows its own page and emails the activation link to montana@createwithmontana.com
        if (/activat/i.test(err.message)) { form.submit(); return; }
        note.textContent = 'That did not go through. Please try again, or use the email address at the foot of this page.';
      })
      .finally(function () { clearTimeout(wait); button.disabled = false; button.textContent = label; });
  });
})();
