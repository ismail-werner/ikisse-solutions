/* Galaxy background: a fixed canvas behind the page. Scrolling flies the camera forward through the
   stars (they stream past and streak with scroll speed), the nebula colour shifts section by section
   and the pointer tilts the view. 2D canvas, no libraries. Reduced motion: one still frame. */
(() => {
  const cv = document.createElement('canvas');
  cv.className = 'galaxy'; cv.setAttribute('aria-hidden', 'true');
  document.body.prepend(cv);
  const g = cv.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W, H, dpr, stars = [], dust = [], shoot = null;
  const N = innerWidth < 700 ? 320 : 700;
  const rnd = (a, b) => a + Math.random() * (b - a);

  function size() {
    dpr = Math.min(devicePixelRatio || 1, 2);
    W = innerWidth; H = innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function seed() {
    stars = Array.from({ length: N }, () => ({ x: rnd(-1, 1), y: rnd(-1, 1), z: Math.random(), h: rnd(195, 225), s: rnd(.6, 1.6) }));
    dust = Array.from({ length: 5 }, (_, i) => ({ x: rnd(0, 1), y: rnd(0, 1), r: rnd(.35, .7), d: rnd(.2, .6), ph: i * 1.3 }));
  }

  // nebula colours by journey progress: sky blue, teal, deep blue, then a warm sunrise at the end
  const stops = [[90, 185, 252], [40, 200, 190], [40, 90, 200], [255, 170, 90]];
  const mix = (p) => {
    const t = Math.min(.999, Math.max(0, p)) * (stops.length - 1), i = t | 0, f = t - i;
    return stops[i].map((v, k) => Math.round(v + (stops[i + 1][k] - v) * f));
  };

  let p = 0, pTarget = 0, vel = 0, last = 0, mx = 0, my = 0, tx = 0, ty = 0, t0 = performance.now();
  function readScroll() {
    const max = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    pTarget = Math.min(1, Math.max(0, scrollY / max));
  }

  function frame(now) {
    if (window.__paused) return requestAnimationFrame(frame);
    const dt = Math.min(50, now - last) || 16; last = now;
    const prev = p;
    p += (pTarget - p) * Math.min(1, dt / 120);         // eased scroll
    vel += (Math.abs(p - prev) * 900 - vel) * .15;        // streak length follows speed
    mx += (tx - mx) * .05; my += (ty - my) * .05;

    g.clearRect(0, 0, W, H);
    const bg = g.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#04060c'); bg.addColorStop(1, '#070b16');
    g.fillStyle = bg; g.fillRect(0, 0, W, H);

    // nebula: soft additive blobs that drift with scroll and time
    const c = mix(p), c2 = mix(Math.min(1, p + .25)), time = (now - t0) / 1000;
    g.globalCompositeOperation = 'lighter';
    dust.forEach((d, i) => {
      const x = (d.x + Math.sin(time * .05 + d.ph) * .06 - mx * .03 * (i + 1)) * W;
      const y = ((d.y - p * (.6 + d.d)) % 1.4 + 1.4) % 1.4 * H - .2 * H;
      const r = d.r * Math.max(W, H) * .6, col = i % 2 ? c2 : c;
      const gr = g.createRadialGradient(x, y, 0, x, y, r);
      gr.addColorStop(0, `rgba(${col},${.2 * d.d + .08})`); gr.addColorStop(1, `rgba(${col},0)`);
      g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2);
    });

    // stars: fly forward with scroll, drift slowly when idle
    const cam = p * 4 + time * .015, f = Math.max(W, H) * .55;
    for (const s of stars) {
      const z = (((s.z - cam) % 1) + 1) % 1 + .02;
      const k = f / (z * 1.4), x = W / 2 + (s.x - mx * .12) * k, y = H / 2 + (s.y - my * .12) * k;
      if (x < -50 || x > W + 50 || y < -50 || y > H + 50) continue;
      const a = Math.min(1, (1 - z) * 1.4) * (z < .06 ? z / .06 : 1);
      const r = s.s * (1.1 - z) * 1.5;
      const len = Math.min(90, vel * k * .012);
      g.strokeStyle = g.fillStyle = `hsla(${s.h},80%,${80 + (1 - z) * 15}%,${a})`;
      if (len > 1.5) {
        const dx = (x - W / 2), dy = (y - H / 2), m = Math.hypot(dx, dy) || 1;
        g.lineWidth = r; g.beginPath(); g.moveTo(x, y); g.lineTo(x - dx / m * len, y - dy / m * len); g.stroke();
      } else { g.beginPath(); g.arc(x, y, r, 0, 6.283); g.fill(); }
    }

    // a shooting star now and then
    if (!shoot && !reduce && Math.random() < .004) shoot = { x: rnd(.1, .9) * W, y: rnd(0, .4) * H, vx: rnd(10, 16), vy: rnd(4, 8), life: 1 };
    if (shoot) {
      const s = shoot, gr = g.createLinearGradient(s.x, s.y, s.x - s.vx * 9, s.y - s.vy * 9);
      gr.addColorStop(0, `rgba(210,235,255,${s.life})`); gr.addColorStop(1, 'rgba(210,235,255,0)');
      g.strokeStyle = gr; g.lineWidth = 1.5; g.beginPath(); g.moveTo(s.x, s.y); g.lineTo(s.x - s.vx * 9, s.y - s.vy * 9); g.stroke();
      s.x += s.vx; s.y += s.vy; s.life -= .02; if (s.life <= 0) shoot = null;
    }
    g.globalCompositeOperation = 'source-over';
    if (!reduce && !document.hidden) requestAnimationFrame(frame);
  }

  size(); seed(); readScroll(); p = pTarget;
  addEventListener('resize', () => { size(); readScroll(); if (reduce) frame(performance.now()); });
  addEventListener('scroll', readScroll, { passive: true });
  addEventListener('pointermove', (e) => { tx = e.clientX / W - .5; ty = e.clientY / H - .5; }, { passive: true });
  document.addEventListener('visibilitychange', () => { if (!document.hidden && !reduce) requestAnimationFrame(frame); });
  if (reduce) { addEventListener('scroll', () => frame(performance.now()), { passive: true }); frame(performance.now()); }
  else requestAnimationFrame(frame);
})();
