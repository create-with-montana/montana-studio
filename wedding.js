// Wedding Studio: sets every card on the page in the visitor's names, date and palette,
// then carries the names and date into the inquiry form.
(function () {
  var form = document.querySelector('.try-form');
  if (!form) return;
  var ones = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
  var nth = 'zeroth first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth'.split(' ');
  var tens = { 2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety' };
  var two = function (n) { return (n < 10 ? '0' : '') + n; };
  function card(n) { return n < 20 ? ones[n] : tens[Math.floor(n / 10)] + (n % 10 ? '-' + ones[n % 10] : ''); }
  function ord(n) { return n <= 20 ? nth[n] : n === 30 ? 'thirtieth' : tens[Math.floor(n / 10)] + '-' + nth[n % 10]; }
  function put(key, text) { document.querySelectorAll('[data-set="' + key + '"]').forEach(function (el) { el.textContent = text; }); }

  var first = form.elements.first, second = form.elements.second, date = form.elements.date;
  var inquiry = document.querySelector('.inquiry-form'), sample = [first.value, second.value, date.value].join('|');

  // Long names are set smaller so they always fit the card
  function fit(name, key, sizes) {
    document.querySelectorAll('[data-set="' + key + '"]').forEach(function (el) {
      var base = sizes[el.getAttribute('data-fit')];
      if (base) el.style.fontSize = Math.min(base[0], base[1] / Math.max(name.length, 1)) + 'cqw';
    });
  }
  function update() {
    var a = first.value.trim() || 'Odette', b = second.value.trim() || 'Rowan';
    put('first', a); put('second', b); put('fi', a.charAt(0)); put('si', b.charAt(0));
    var sizes = { names: [13.2, 96], place: [17, 108], letter: [15.5, 118] };
    fit(a, 'first', sizes); fit(b, 'second', sizes);
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(date.value);
    if (m && +m[1] >= 2000 && +m[1] < 2100) {
      var d = new Date(+m[1], +m[2] - 1, +m[3]);
      var day = d.toLocaleDateString('en-CA', { weekday: 'long' }), month = d.toLocaleDateString('en-CA', { month: 'long' });
      put('day', day + ', the ' + ord(d.getDate()) + ' of ' + month);
      put('year', 'two thousand' + (+m[1] % 100 ? ' ' + card(+m[1] % 100) : ''));
      put('d', two(d.getDate())); put('m', two(d.getMonth() + 1)); put('y', two(+m[1] % 100));
      var by = new Date(d); by.setDate(by.getDate() - 49);
      put('by', by.toLocaleDateString('en-CA', { month: 'long' }) + ' ' + by.getDate());
    }
    if (inquiry && [first.value, second.value, date.value].join('|') !== sample) {
      inquiry.elements.couple.value = a + ' & ' + b;
      inquiry.elements.wedding_date.value = date.value;
    }
  }
  form.addEventListener('input', function (e) {
    if (e.target.name === 'tone') { document.body.setAttribute('data-tone', e.target.value); if (inquiry) inquiry.elements.palette.value = e.target.value; }
    else update();
  });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  update();
})();
