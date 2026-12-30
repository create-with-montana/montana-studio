// Motion: scroll-linked parallax and reveals, shared by every page.
//   data-progress="pin"   writes --p (0 to 1) while a tall track scrolls past its sticky child
//   data-progress="pass"  writes --p from the moment the element enters until it leaves
//   data-progress="enter" writes --p from entering until its centre reaches the centre of the screen
//   data-drift="60"       floats the element up to 60px against the scroll
//   data-pan              slides a photo inside its frame
//   data-reveal           fades and lifts in once ("clear" sharpens from fog, "open" unveils a photo)
//   data-light            words brighten one by one as the paragraph is read
// Nothing here runs for visitors who prefer reduced motion: the page is simply still.
(function () {
  var root = document.documentElement;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  root.classList.add('motion');
  var all = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var clamp = function (n, a, b) { return Math.min(b, Math.max(a, n)); };

  // Pages without their own markup for it still get a gentle reveal
  all('.about-intro h1, .about-intro .body, .founder h2, .founder .bio, .faq-head, .qa, .legal h1').forEach(function (el) {
    if (!el.hasAttribute('data-reveal')) el.setAttribute('data-reveal', '');
  });

  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('is-in'); seen.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -12% 0px' });
  all('[data-reveal]').forEach(function (el) { seen.observe(el); });

  // Split a paragraph into words, keeping any italics
  function words(el) {
    var walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), nodes = [], out = [];
    while (walk.nextNode()) nodes.push(walk.currentNode);
    nodes.forEach(function (n) {
      var frag = document.createDocumentFragment();
      n.nodeValue.split(/(\s+)/).forEach(function (t) {
        if (!t.trim()) { frag.appendChild(document.createTextNode(t)); return; }
        var s = document.createElement('span'); s.textContent = t; frag.appendChild(s); out.push(s);
      });
      n.parentNode.replaceChild(frag, n);
    });
    return out;
  }

  var items = [];
  function add(el, kind, extra) { items.push(Object.assign({ el: el, kind: kind, now: null }, extra)); }
  all('[data-progress]').forEach(function (el) { add(el, el.getAttribute('data-progress')); });
  all('[data-drift]').forEach(function (el) { add(el, 'drift', { by: parseFloat(el.getAttribute('data-drift')) }); });
  all('[data-pan]').forEach(function (el) { add(el, 'pan'); });
  all('[data-light]').forEach(function (el) { add(el, 'light', { words: words(el) }); });

  var vh, small, running = false;
  function measure() {
    vh = window.innerHeight; small = window.innerWidth < 761;
    items.forEach(function (i) { if (i.kind === 'drift') i.el.style.translate = 'none'; });
    items.forEach(function (i) {
      var r = (i.kind === 'pan' ? i.el.parentNode : i.el).getBoundingClientRect();
      i.top = r.top + window.scrollY; i.h = r.height;
    });
    items.forEach(function (i) { if (i.kind === 'drift' && i.now !== null) draw(i); });
    wake();
  }
  function target(i) {
    var y = i.top - window.scrollY; // distance from the top of the screen
    if (i.kind === 'pin') return clamp(-y / Math.max(1, i.h - vh), 0, 1);
    if (i.kind === 'enter') return clamp((vh - y) / ((vh + i.h) / 2), 0, 1);
    if (i.kind === 'light') return clamp((vh * .88 - y) / (vh * .45 + i.h * .5), 0, 1);
    if (i.kind === 'pass') return clamp((vh - y) / (vh + i.h), 0, 1);
    return clamp((y + i.h / 2 - vh / 2) / (vh / 2 + i.h / 2), -1, 1); // drift and pan: -1 to 1
  }
  function draw(i) {
    var v = i.now;
    if (i.kind === 'drift') i.el.style.translate = '0 ' + (v * i.by * (small ? .35 : 1)).toFixed(1) + 'px';
    else if (i.kind === 'pan') i.el.style.translate = '0 ' + (v * -9).toFixed(2) + '%';
    else if (i.kind === 'light') i.words.forEach(function (w, n) { w.style.opacity = clamp(v * (i.words.length + 5) - n, .22, 5) / 5 + .2; });
    else { i.el.style.setProperty('--p', v.toFixed(4)); if (i.on) i.on(v); }
  }
  function frame() {
    var busy = false;
    items.forEach(function (i) {
      var t = target(i);
      if (i.now === null) { i.now = t; draw(i); return; }
      var d = t - i.now;
      if (Math.abs(d) < .0004) { if (d) { i.now = t; draw(i); } return; }
      i.now += d * .13; busy = true; draw(i);
    });
    if (busy) requestAnimationFrame(frame); else running = false;
  }
  function wake() { if (!running) { running = true; requestAnimationFrame(frame); } }

  // Touchpoints: one pinned stage, one touchpoint in focus at a time
  var track = document.querySelector('.tp-track');
  if (track) {
    var stops = all('.tp'), marks = all('.tp-list button'), at = -1;
    var show = function (p) {
      var n = clamp(Math.floor(p * stops.length), 0, stops.length - 1);
      if (n === at) return;
      at = n;
      stops.forEach(function (s, k) { s.classList.toggle('is-on', k === n); });
      marks.forEach(function (m, k) { if (k === n) m.setAttribute('aria-current', 'step'); else m.removeAttribute('aria-current'); });
    };
    items.forEach(function (i) { if (i.el === track) i.on = show; });
    marks.forEach(function (m, k) {
      m.addEventListener('click', function () {
        var top = track.getBoundingClientRect().top + window.scrollY;
        window.scrollTo({ top: top + (track.offsetHeight - vh) * (k + .5) / stops.length, behavior: 'smooth' });
      });
    });
  }

  window.addEventListener('scroll', wake, { passive: true });
  window.addEventListener('resize', measure);
  window.addEventListener('load', measure);
  if (window.ResizeObserver) new ResizeObserver(measure).observe(document.body);
  measure();
})();

// The menu bar turns to glass once the page moves
(function () {
  var bar = document.querySelector('.topbar');
  if (!bar) return;
  function set() { bar.classList.toggle('solid', window.scrollY > window.innerHeight * .12); }
  window.addEventListener('scroll', set, { passive: true }); set();
})();
