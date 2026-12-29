/* Mission check, scroll flight line, title lines and the pause-motion button. */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!reduce) {
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'pause'; btn.textContent = 'Pause motion'; btn.setAttribute('aria-pressed', 'false');
    btn.onclick = () => { window.__paused = !window.__paused; btn.setAttribute('aria-pressed', String(window.__paused)); btn.textContent = window.__paused ? 'Play motion' : 'Pause motion'; };
    document.body.append(btn);
  }

  const flight = document.querySelector('.flight');
  if (flight) {
    const move = () => { const max = document.documentElement.scrollHeight - innerHeight; flight.style.transform = `scaleX(${max > 0 ? Math.min(1, scrollY / max) : 0})`; };
    addEventListener('scroll', move, { passive: true }); move();
  }

  if (!reduce && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.remove('fx-wait'); io.unobserve(e.target); } }));
    document.querySelectorAll('.section-head').forEach((el) => { el.classList.add('fx-wait'); io.observe(el); });
  }

  const form = document.getElementById('check-form');
  if (!form) return;
  const RISK = {
    storm: ['Space weather plan', ['Model drag for your orbit under G1 to G5 storms.', 'Write the storm response: attitude, power and command list.', 'Rehearse the response with your operators.']],
    software: ['Flight software review', ['Trace every fault to the safe mode that catches it.', 'Test that an update can be rolled back.', 'Rank the fixes by mission risk.']],
    ops: ['Operations review', ['Map ground passes against the alerts you need.', 'Write procedures for the failures you expect.', 'Run a failure drill with your team.']],
    unsure: ['Mission risk review', ['Walk through the design and the operating plan.', 'List what could end the mission.', 'Agree which risk to work on first.']],
  };
  const ORBIT = {
    low: 'Below 400 km, storm drag can bring a satellite down, so plan for it early.',
    mid: 'From 400 to 600 km, storms still add drag and radiation upsets matter.',
    high: 'Above 600 km, drag is weaker and radiation dose needs more attention.',
  };
  const STAGE = {
    design: 'While you are designing, fixes are cheapest.',
    build: 'While you are building, test fault handling before launch.',
    fly: 'In flight, the work is limited to software uploads and procedures.',
  };
  const out = { name: document.getElementById('check-name'), steps: document.getElementById('check-steps'), orbit: document.getElementById('check-orbit'), mail: document.getElementById('check-mail'), copy: document.getElementById('check-copy') };

  // the answers live in the URL, so a result can be shared as a link
  new URLSearchParams(location.search).forEach((v, k) => {
    const el = [...form.elements].find((e) => e.name === k && e.value === v);
    if (el) el.checked = true;
  });
  let text = '';
  function render() {
    const d = new FormData(form), [name, steps] = RISK[d.get('risk')], note = `${STAGE[d.get('stage')]} ${ORBIT[d.get('orbit')]}`;
    out.name.textContent = name;
    out.steps.replaceChildren(...steps.map((s) => Object.assign(document.createElement('li'), { textContent: s })));
    out.orbit.textContent = note;
    text = `Ikisse Solutions mission check\n\nSuggested service: ${name}\n${steps.map((s, i) => `${i + 1}. ${s}`).join('\n')}\n\n${note}`;
    out.mail.href = `mailto:?subject=${encodeURIComponent('Consultation: ' + name)}&body=${encodeURIComponent(text)}`;
    out.copy.textContent = 'Copy plan';
  }
  form.addEventListener('change', () => {
    render();
    const q = new URLSearchParams(new FormData(form));
    history.replaceState(null, '', `${location.pathname}?${q}${location.hash}`);
  });
  out.copy.onclick = async () => {
    try { await navigator.clipboard.writeText(text); out.copy.textContent = 'Plan copied'; }
    catch { out.copy.textContent = 'Copy failed, use email'; }
  };
  render();
})();
