def load(p): return open(p, encoding='utf-8').read()
def save(p, s): open(p, 'w', encoding='utf-8').write(s)
def r(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b, 1)
FONT = '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@1,100..125,600..700&display=swap" rel="stylesheet">\n'

def radios(name, legend, opts, on):
    items = ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == on else ""}><span>{t}</span></label>' for v, t in opts)
    return f'          <fieldset><legend>{legend}</legend><div class="opts">{items}</div></fieldset>\n'

check = '''  <section class="section" id="check" aria-labelledby="check-h">
    <div class="wrap">
      <div class="section-head"><h2 id="check-h">Run a mission check</h2><p>Three answers give you a starting plan. Nothing is sent until you email it.</p></div>
      <div class="check">
        <form id="check-form">
''' + radios('orbit', 'Where does it fly?', [('low', 'Below 400 km'), ('mid', '400 to 600 km'), ('high', 'Above 600 km')], 'mid') \
    + radios('stage', 'Where is the mission?', [('design', 'Designing'), ('build', 'Building'), ('fly', 'Flying')], 'build') \
    + radios('risk', 'What worries you most?', [('storm', 'Solar storms'), ('software', 'Software faults'), ('ops', 'Operations'), ('unsure', 'Not sure yet')], 'storm') \
    + '''        </form>
        <div class="check__out" aria-live="polite">
          <p class="small">Suggested service</p>
          <span class="check__name" id="check-name">Space weather plan</span>
          <ol id="check-steps"></ol>
          <p id="check-orbit"></p>
          <p class="small">A starting point, not an engineering assessment.</p>
          <div class="btn-row"><a class="btn btn--primary" id="check-mail" href="mailto:?subject=Consultation">Email this plan</a><button class="btn btn--secondary" id="check-copy" type="button">Copy plan</button></div>
        </div>
      </div>
    </div>
  </section>

'''

s = load('index.html')
s = r(s, '<link rel="stylesheet" href="assets/system.css">', FONT + '<link rel="stylesheet" href="assets/system.css">')
s = r(s, '</head>', '<link rel="stylesheet" href="assets/brand.css">\n</head>')
s = r(s, '  <section class="section ground-surface" id="orbit"', check + '  <section class="section ground-surface" id="orbit"')
s = r(s, '<div class="nav__item"><a class="nav__link" href="#orbit">Why now</a></div>', '<div class="nav__item"><a class="nav__link" href="#check">Mission check</a></div>\n      <div class="nav__item"><a class="nav__link" href="#orbit">Why now</a></div>')
s = r(s, '<a class="btn btn--primary" href="#contact">Book a consultation</a><a class="btn btn--secondary" href="demo.html">Try the storm demo</a>', '<a class="btn btn--primary" href="#check">Run a mission check</a><a class="btn btn--secondary" href="demo.html">Try the storm demo</a>')
s = r(s, '<main id="top">', '<div class="flight" aria-hidden="true"></div>\n\n<main id="top">')
s = r(s, '<script src="assets/premium.js" defer></script>', '<script src="assets/premium.js" defer></script>\n<script src="assets/brand.js" defer></script>')
s = s.replace('alt="Ikisse Solutions" width', 'alt="Ikisse Solutions" translate="no" width')
save('index.html', s)

s = load('demo.html')
s = r(s, '<style>', FONT + '<style>')
s = r(s, '</head>', '<link rel="stylesheet" href="assets/brand.css">\n</head>')
s = r(s, '<button id="play" type="button">', '<button id="play" class="run" type="button">')
s = r(s, '<script', '<script src="assets/brand.js" defer></script>\n<script')
save('demo.html', s)

for p, head in [('assets/planet.js', '  function frame() {\n'), ('assets/galaxy.js', None)]:
    s = load(p)
    if head is None:
        i = s.index('function frame('); head = s[s.rindex('\n', 0, i) + 1: s.index('\n', i) + 1]
        assert head.rstrip().endswith('{'), head
    s = r(s, head, head + '    if (window.__paused) return requestAnimationFrame(frame);\n')
    save(p, s)
print('ok')
