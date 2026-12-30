// "One Step at a Time": a bundle of threads that starts in a tangle and is combed
// straight as you scroll. Left to right (top to bottom on phones) the four stages are
//   Listen: loops and knots   Map: threads drawn apart, points marked
//   Build: joined into an even grid   Run: straight lines with light running along them
// It pauses off screen, and is drawn once, complete and still, for reduced motion.
(function () {
  var sec = document.querySelector('.comb'), cv = sec && sec.querySelector('canvas');
  if (!cv || !cv.getContext) return;
  var cx = cv.getContext('2d'), still = !document.documentElement.classList.contains('motion');
  var steps = [].slice.call(sec.querySelectorAll('li')), track = sec.parentNode;
  var W, H, tall, N, SEG = 260, threads, now = still ? 1 : 0, aim = now, shown = false, raf = 0, px = -9999, py = -9999, push = 0;

  var smooth = function (a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
  var seed = 7, rnd = function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };

  function build() {
    var r = cv.getBoundingClientRect(), d = Math.min(2, window.devicePixelRatio || 1);
    W = r.width; H = r.height; tall = H > W; cv.width = W * d; cv.height = H * d; cx.setTransform(d, 0, 0, d, 0, 0);
    N = tall ? 9 : 17; seed = 7; threads = [];
    var order = []; for (var i = 0; i < N; i++) order.push(i);
    for (i = N - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = order[i]; order[i] = order[j]; order[j] = t; }
    for (i = 0; i < N; i++) threads.push({
      lane: (i + .5) / N - .5, mid: (order[i] + .5) / N - .5, turn: .5 + rnd() * .17,
      f: [2 + rnd() * 3, 5 + rnd() * 5, 9 + rnd() * 7], o: [rnd() * 6.3, rnd() * 6.3, rnd() * 6.3], loop: 7 + rnd() * 8, lo: rnd() * 6.3,
      gold: rnd() > .72, node: [.29 + rnd() * .06, .38 + rnd() * .07], speed: .05 + rnd() * .05, at: rnd()
    });
  }

  // a point on thread k; t runs along the bundle, returns [along, across] in pixels
  function point(k, t, time) {
    var knot = 1 - smooth(.12, .33, t), wander = 1 - smooth(.3, .56, t);
    var L = tall ? H : W, B = tall ? W : H;
    var a = t * L, live = time * .00022;
    var y = (Math.sin(t * 6.3 * k.f[0] + k.o[0] + live) * .25 + Math.sin(t * 6.3 * k.f[1] + k.o[1] - live * 1.4) * .15) * knot;
    y += Math.sin(t * 6.3 * k.f[1] * .7 + k.o[2] + live) * .045 * wander;
    a += Math.cos(t * 6.3 * k.loop + k.lo + live) * L * .032 * knot; y += Math.sin(t * 6.3 * k.loop + k.lo + live) * .12 * knot;
    var lane = k.mid * smooth(.08, .36, t);                    // drawn apart, still out of order
    lane += (k.lane - k.mid) * smooth(k.turn - .05, k.turn + .05, t); // then each crosses to its own place
    y += lane * .84;
    return [a, B / 2 + y * B * .92];
  }
  function xy(p) {
    var x = tall ? p[1] : p[0], y = tall ? p[0] : p[1];
    if (push > .01) { var dx = x - px, dy = y - py, q = dx * dx + dy * dy, m = 34 * push * Math.exp(-q / 9000); if (m > .3) { q = Math.sqrt(q) || 1; x += dx / q * m; y += dy / q * m; } }
    return [x, y];
  }

  function draw(time) {
    if (still) time = 0;
    cx.clearRect(0, 0, W, H); cx.lineCap = 'round';
    threads.forEach(function (k, n) {
      var end = Math.min(1, now * (1.04 + .1 * Math.sin(n * 2.4) * (1 - now))), i, p, g = tall ? cx.createLinearGradient(0, 0, 0, H) : cx.createLinearGradient(0, 0, W, 0);
      if (end <= .002) return;
      var c = k.gold ? '214,176,120' : '232,222,206';
      g.addColorStop(0, 'rgba(' + c + ',.42)'); g.addColorStop(.45, 'rgba(' + c + ',.6)'); g.addColorStop(1, 'rgba(' + c + ',.86)');
      cx.strokeStyle = g; cx.lineWidth = k.gold ? 1.7 : 1.25; cx.beginPath();
      for (i = 0; i <= SEG; i++) { var t = Math.min(end, i / SEG); p = xy(point(k, t, time)); i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1]); if (t >= end) break; }
      cx.stroke();
      // Map: mark what we find. Build: line it up.
      k.node.concat([.7, .76]).forEach(function (t, m) {
        var s = smooth(t, t + .03, end); if (!s || (m > 1 && (n + m) % 2)) return;
        p = xy(point(k, t, time)); cx.beginPath(); cx.arc(p[0], p[1], (m > 1 ? 3.1 : 3.8) * s, 0, 6.3);
        cx.fillStyle = m > 1 ? 'rgb(' + c + ')' : '#2b231c'; cx.fill(); if (m < 2) { cx.lineWidth = 1.2; cx.strokeStyle = 'rgba(' + c + ',.95)'; cx.stroke(); }
      });
      // light travelling the thread: held up in the tangle, quick once the way is clear
      if (still) return;
      var u = (k.at + time * .001 * k.speed) % 1, at = Math.pow(u, .62); if (at > end) return;
      var fade = Math.min(1, u * 8, (1 - u) * 10) * (.35 + .65 * smooth(.3, .8, at));
var len = .012 + .05 * smooth(.45, .9, at), q = null;
      for (i = 0; i <= 14; i++) {
        p = xy(point(k, Math.max(0, at - len * i / 14), time));
        if (q) { cx.beginPath(); cx.moveTo(q[0], q[1]); cx.lineTo(p[0], p[1]); cx.lineWidth = 2.6 * (1 - i / 16); cx.strokeStyle = 'rgba(255,236,204,' + fade * (1 - i / 15) + ')'; cx.stroke(); }
        q = p;
      }
    });
    // the uprights that tie the threads together in Build
    [.7, .76].forEach(function (t) {
      var s = smooth(t, t + .07, now); if (!s) return;
      var a = xy(point(threads[0], t, time)), b = xy(point(threads[N - 1], t, time)); cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s);
      cx.strokeStyle = 'rgba(232,222,206,.42)'; cx.lineWidth = 1; cx.stroke();
    });
  }

  function read() {
    if (still) return;
    var r = track.getBoundingClientRect(), v = window.innerHeight, p;
    if (getComputedStyle(sec).position === 'sticky') p = -r.top / (r.height - v) * 1.12 + .1; // already begun on arrival
    else { r = cv.getBoundingClientRect(); p = (v * .72 - r.top) / r.height; }
    aim = Math.min(1, Math.max(0, p));
  }
  function light() { steps.forEach(function (s, i) { s.classList.toggle('on', now > i * .25 + (i ? .03 : -1)); }); sec.style.setProperty('--at', now.toFixed(4)); }
  function tick(time) {
    raf = 0; now += (aim - now) * .09; if (Math.abs(aim - now) < .0005) now = aim;
    push *= .97; draw(time); light(); if (shown && !still) raf = requestAnimationFrame(tick);
  }
  function wake() { if (!raf) raf = requestAnimationFrame(tick); }

  build(); light(); draw(0);
  addEventListener('scroll', read, { passive: true });
  addEventListener('resize', function () { if (cv.clientWidth !== Math.round(W) || cv.clientHeight !== Math.round(H)) build(); read(); draw(0); });
  cv.addEventListener('pointermove', function (e) { if (still || e.pointerType === 'touch') return; var r = cv.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top; push = Math.min(1, push + .12); });
  new IntersectionObserver(function (e) { shown = e[0].isIntersecting; if (shown) { read(); wake(); } }).observe(sec);
})();
