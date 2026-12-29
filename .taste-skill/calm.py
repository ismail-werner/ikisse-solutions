import re
def load(p): return open(p, encoding='utf-8').read()
def save(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600&display=swap" rel="stylesheet">'
IMG = 'assets/img/photo-'

def head(title, desc, extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="share.jpg">
<meta name="theme-color" content="#030a16">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="assets/site.css">
{extra}</head>
<body>
'''
def header(home=''):
    links = ''.join(f'<a href="{h}">{t}</a>' for h, t in [(home + '#services', 'Services'), (home + '#check', 'Mission check'), (home + '#why', 'Why now'), (home + '#process', 'Process'), ('demo.html', 'Storm demo'), (home + '#contact', 'Contact')])
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="logo" href="index.html"><img src="assets/logo.png" alt="Ikisse Solutions" translate="no" width="1425" height="177"></a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav id="nav" aria-label="Main">{links}</nav>
</div></header>
'''
def card(img, h, w, alt, title, text):
    return f'<article class="card"><img src="{IMG}{img}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><div><h3>{title}</h3><p>{text}</p></div></article>\n'
def radios(name, legend, opts, on):
    items = ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == on else ""}><span>{t}</span></label>' for v, t in opts)
    return f'<fieldset><legend>{legend}</legend><div class="opts">{items}</div></fieldset>\n'

index = head('Ikisse Solutions: satellite technology consulting', 'Ikisse Solutions advises satellite teams on flight software, space weather resilience and mission operations.') + header() + f'''<main id="main">
<section class="hero" aria-labelledby="hero-h">
  <img src="{IMG}f150706880.webp" srcset="{IMG}f150706880-960.webp 960w, {IMG}f150706880.webp 1280w" sizes="100vw" width="1280" height="853" alt="" fetchpriority="high">
  <div class="wrap">
    <h1 id="hero-h">Satellite technology consulting</h1>
    <p>Ikisse Solutions helps satellite teams design, test and protect spacecraft, from flight software to solar storm planning.</p>
    <div class="btns"><a class="btn" href="#contact">Book a consultation</a><a class="btn btn--line" href="#check">Run a mission check</a></div>
  </div>
</section>

<section class="band" id="services" aria-labelledby="services-h"><div class="wrap">
  <h2 id="services-h">Services</h2>
  <p class="lead">A satellite cannot be repaired by hand. We find the weak points while they can still be fixed on the ground or by upload.</p>
  <div class="cols">
''' + card('f185395772-960.webp', 640, 960, 'City lights seen from low orbit', 'Flight software', 'Fault handling, safe modes and updates that can be rolled back, in C++, Rust or Python.') \
    + card('f152356890-960.webp', 640, 960, 'Aurora above Earth, seen from orbit', 'Space weather', 'Drag and radiation plans for the storms your orbit will meet.') \
    + card('f153456016-960.webp', 539, 960, 'A hurricane seen from orbit', 'Mission operations', 'Ground passes, alerts and procedures your team can follow.') + '''  </div>
</div></section>

<section class="band band--grey" id="check" aria-labelledby="check-h"><div class="wrap">
  <h2 id="check-h">Run a mission check</h2>
  <p class="lead">Three answers give you a starting plan. Nothing is sent until you email it.</p>
  <div class="split">
    <form id="check-form">
''' + radios('orbit', 'Where does it fly?', [('low', 'Below 400 km'), ('mid', '400 to 600 km'), ('high', 'Above 600 km')], 'mid') \
    + radios('stage', 'Where is the mission?', [('design', 'Designing'), ('build', 'Building'), ('fly', 'Flying')], 'build') \
    + radios('risk', 'What worries you most?', [('storm', 'Solar storms'), ('software', 'Software faults'), ('ops', 'Operations'), ('unsure', 'Not sure yet')], 'storm') + '''    </form>
    <div class="result" aria-live="polite">
      <p class="small">Suggested service</p>
      <h3 id="check-name">Space weather plan</h3>
      <ol id="check-steps"></ol>
      <p id="check-orbit"></p>
      <p class="small">A starting point, not an engineering assessment.</p>
      <div class="btns"><a class="btn" id="check-mail" href="mailto:?subject=Consultation">Email this plan</a><button class="btn btn--line" id="check-copy" type="button">Copy plan</button></div>
    </div>
  </div>
</div></section>

<section class="band band--navy" id="why" aria-labelledby="why-h"><div class="wrap split">
  <div>
    <h2 id="why-h">Why satellite teams need advice now</h2>
    <p class="lead">The Sun's 11-year cycle is at its peak and low orbit has never been this crowded. One bad storm now reaches thousands of satellites at once.</p>
    <a class="btn" href="demo.html">Try the storm demo</a>
  </div>
  <div class="figures">
    <div><b>40</b><span>Starlink satellites lost to one storm, February 2022 (up to 40 of 49)</span></div>
    <div><b>10,000</b><span>active satellites now fly in low Earth orbit</span></div>
  </div>
</div></section>

<section class="band" id="process" aria-labelledby="process-h"><div class="wrap">
  <h2 id="process-h">How a project runs</h2>
  <p class="lead">Three steps, each ending in something your team can use.</p>
  <ol class="steps cols">
    <li><h3>Scope</h3><p>We agree on the mission, the risk that worries you and the outcome.</p></li>
    <li><h3>Review</h3><p>We study your design, code and procedures with your engineers.</p></li>
    <li><h3>Deliver</h3><p>You get a written report with fixes in priority order.</p></li>
  </ol>
</div></section>

<section class="band band--grey" aria-labelledby="faq-h"><div class="wrap">
  <h2 id="faq-h">Questions from satellite teams</h2>
  <details><summary>Who does Ikisse Solutions work with?</summary><p>Satellite teams, from university cubesat groups to commercial operators.</p></details>
  <details><summary>What does a consulting project deliver?</summary><p>A written report, ranked fixes and a working session with your engineers.</p></details>
  <details><summary>Which storms does the planning cover?</summary><p>Geomagnetic storms, which take one to three days to arrive, and fast radiation events.</p></details>
  <details><summary>How do we start a consultation?</summary><p>Book a consultation and tell us your mission and your biggest risk.</p></details>
</div></section>

<section class="band band--navy" id="contact" aria-labelledby="contact-h"><div class="wrap">
  <h2 id="contact-h">Book a consultation</h2>
  <p class="lead">Tell us about your satellite. We start with the risk that matters most.</p>
  <a class="btn" href="mailto:?subject=Consultation">Book a consultation</a>
</div></section>
</main>
'''
foot = '''<footer class="foot"><div class="wrap">
  <div class="row">
    <div><a class="logo" href="index.html"><img src="assets/logo.png" alt="Ikisse Solutions" translate="no" width="1425" height="177"></a><p>Consulting for satellite technologies.</p></div>
    <p class="small" style="color:inherit;max-width:48ch">Sources: SpaceX update of 12 February 2022; NOAA Space Weather Prediction Center.</p>
  </div>
  <div class="legal">&copy; 2026 Ikisse Solutions &middot; <a href="credits.html">Photographs via Wikimedia Commons</a></div>
</div></footer>
<script src="assets/site.js" defer></script>
</body>
</html>
'''
save('index.html', index + foot)

old = load('credits.html')
items = re.findall(r'<li><a href="https://commons.*?</li>', old, re.S)
assert len(items) >= 4, items
save('credits.html', head('Ikisse Solutions: photograph credits', 'Sources and licences of the photographs on this website.') + header('index.html') +
     '<main id="main"><section class="band"><div class="wrap"><h1>Photograph credits</h1><ul>\n' + '\n'.join(items) + '\n</ul></div></section></main>\n' + foot)

d = load('demo.html')
css = d[d.index('<style>') + 7:d.index('</style>')]
css = css[css.index('.grid{'):]
body = d[d.index('<h1>'):d.index('<script', d.index('<main'))].replace('class="run"', 'class="btn"')
script = d[d.rindex('<script>'):d.rindex('</script>') + 9]
assert 'getElementById' in script
extra = '<style>\n:root{--bg:#030a16;--acc:#5ab9fc;--ok:#7dffc4;--bad:#ff8a5c;--lines:rgb(255 255 255/.14)}\nbody{background:var(--navy);color:#fff}\nmain{padding-top:48px}\n' + css.replace('var(--line)', 'var(--lines)').replace('var(--muted)', '#a9b6c9').replace('var(--ink)', '#fff').replace('border-radius:20px', 'border-radius:0').replace('border-radius:14px', 'border-radius:0').replace("font:500 16px Epilogue;", '').replace('Epilogue', 'inherit') + '</style>\n'
extra = re.sub(r'^button\b.*\n|^:focus-visible.*\n', '', extra, flags=re.M)
body = body.rstrip()
assert body.endswith('</main>'), body[-80:]
save('demo.html', head('Ikisse Solutions: storm simulator for one satellite', 'Pick a storm and an orbit, then watch one satellite with and without a storm plan.', extra) + header('index.html') +
     '<main id="main"><div class="wrap">\n  ' + body + '\n<script src="assets/site.js" defer></script>\n' + script + '\n</body>\n</html>\n')
print('ok')
