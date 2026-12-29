/* Premium layer: intro loader, storm HUD in the hero, cursor ring. Plain JS. */
(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1. intro: a counter, then the cover lifts. Skipped for reduced motion, automation and ?nointro.
  const skip = reduce || navigator.webdriver || /nointro/.test(location.search);
  const intro = document.getElementById('intro');
  if (intro) {
    if (skip) intro.remove();
    else {
      root.classList.add('is-intro');
      const num = intro.querySelector('[data-count]'), bar = intro.querySelector('[data-bar]');
      const t0 = performance.now(), dur = 1700;
      (function tick(now) {
        const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
        num.textContent = String(Math.round(e * 100)).padStart(3, '0'); bar.style.transform = `scaleX(${e})`;
        if (k < 1) return requestAnimationFrame(tick);
        intro.classList.add('is-done'); root.classList.remove('is-intro');
        setTimeout(() => intro.remove(), 1200);
      })(t0);
    }
  }

  // 2. HUD: follows the planet's storm cycle (window.__storm), shown only over the hero
  const hud = document.getElementById('hud');
  if (hud) {
    const lvl = hud.querySelector('[data-level]'), segs = [...hud.querySelectorAll('[data-seg] i')], clk = hud.querySelector('[data-clock]'), kp = hud.querySelector('[data-kp]');
    const names = ['Quiet', 'G1 watch', 'G2 watch', 'G3 storm', 'G4 storm'];
    let lastLvl = -1;
    setInterval(() => {
      const s = window.__storm || 0, k = Math.round(1 + s * 8), L = Math.min(4, Math.round(s * 4));
      if (L !== lastLvl) { lvl.textContent = names[L]; lastLvl = L; }
      kp.textContent = 'Kp ' + k; segs.forEach((el, i) => el.classList.toggle('on', i < k));
      clk.textContent = new Date().toISOString().slice(11, 19) + ' UTC';
      hud.classList.toggle('is-hot', s > .5);
    }, 250);
    const onScroll = () => hud.classList.toggle('is-off', scrollY > innerHeight * .55);
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // 3. cursor ring on devices with a pointer
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !reduce) {
    const ring = document.createElement('div'); ring.className = 'cursor-ring'; ring.setAttribute('aria-hidden', 'true'); document.body.append(ring);
    let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y;
    addEventListener('pointermove', (e) => { x = e.clientX; y = e.clientY; ring.classList.add('on'); }, { passive: true });
    document.addEventListener('pointerover', (e) => ring.classList.toggle('big', !!e.target.closest('a,button,.btn,[data-hover]')));
    (function loop() { cx += (x - cx) * .18; cy += (y - cy) * .18; ring.style.transform = `translate(${cx}px,${cy}px)`; requestAnimationFrame(loop); })();
  }
})();
