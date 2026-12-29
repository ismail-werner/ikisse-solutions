/* Mobile menu and mission check. */
(() => {
  const menu = document.querySelector('.menu'), nav = document.getElementById('nav');
  if (menu) {
    const set = (open) => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', String(open)); };
    menu.onclick = () => set(!nav.classList.contains('open'));
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
    addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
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
  const $ = (id) => document.getElementById(id);
  const copy = $('check-copy');

  // the answers live in the URL, so a result can be shared as a link
  new URLSearchParams(location.search).forEach((v, k) => {
    const el = [...form.elements].find((e) => e.name === k && e.value === v);
    if (el) el.checked = true;
  });
  let text = '';
  function render() {
    const d = new FormData(form), [name, steps] = RISK[d.get('risk')], note = `${STAGE[d.get('stage')]} ${ORBIT[d.get('orbit')]}`;
    $('check-name').textContent = name;
    $('check-steps').replaceChildren(...steps.map((s) => Object.assign(document.createElement('li'), { textContent: s })));
    $('check-orbit').textContent = note;
    text = `Ikisse Solutions mission check\n\nSuggested service: ${name}\n${steps.map((s, i) => `${i + 1}. ${s}`).join('\n')}\n\n${note}`;
    $('check-mail').href = `mailto:?subject=${encodeURIComponent('Consultation: ' + name)}&body=${encodeURIComponent(text)}`;
    copy.textContent = 'Copy plan';
  }
  form.addEventListener('change', () => {
    render();
    history.replaceState(null, '', `${location.pathname}?${new URLSearchParams(new FormData(form))}${location.hash}`);
  });
  copy.onclick = async () => {
    try { await navigator.clipboard.writeText(text); copy.textContent = 'Plan copied'; }
    catch { copy.textContent = 'Copy failed, use email'; }
  };
  render();
})();
