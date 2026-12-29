import re
def load(p): return open(p, encoding='utf-8').read()
def save(p, s): open(p, 'w', encoding='utf-8').write(s)
s = load('index.html')
def r(a, b, n=1):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, n)

# head
r('<title>Astrel: space weather AI for satellites</title>', '<title>Ikisse Solutions: satellite technology consulting</title>')
s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Ikisse Solutions advises satellite teams on flight software, space weather resilience and mission operations.">', s)
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Ikisse Solutions: satellite technology consulting">', s)
s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Consulting for satellite teams, from flight software to solar storm planning.">', s)

# logo styles
r('/* hero window: an operations console drawn in HTML */', '''/* brand logo */
.brand { display: block; height: 22px; width: auto; }
.footer__mark .brand { height: auto; width: min(100%, 420px); }
#intro .intro__brand { width: min(520px, 78vw); height: auto; }
@media (max-width: 1100px) { .brand { height: 18px; } }
/* hero window: an operations console drawn in HTML */''')
r('<span class="intro__logo">A</span>', '<img class="intro__brand" src="assets/logo.png" alt="" width="1425" height="177">')
r('ASTREL · SPACE WEATHER AI', 'SATELLITE TECHNOLOGY CONSULTING')
r('<span class="mark mark--initial" aria-hidden="true">A</span>Astrel</a>', '<img class="brand" src="assets/logo.png" alt="Ikisse Solutions" width="1425" height="177"></a>')
r('<a class="footer__mark" href="#top">Astrel</a>', '<a class="footer__mark" href="#top"><img class="brand" src="assets/logo.png" alt="Ikisse Solutions" width="1425" height="177"></a>')

# nav
r('#autonomy">Problem</a></div>', '#autonomy">Problems</a></div>')
r('#platform">Product</a></div>', '#platform">Services</a></div>')
r('\n      <div class="nav__item"><a class="nav__link" href="#faq">Questions</a></div>', '')
r('<a class="btn btn--primary" href="#contact">Request a demo</a>\n    </div>', '<a class="btn btn--primary" href="#contact">Book a consultation</a>\n    </div>')

# hero
r('<a class="pill" href="#orbit"><span>Built for solar maximum</span><span class="muted">See why now</span></a>', '<a class="pill" href="#platform"><span>For satellite teams</span><span class="muted">See the services</span></a>')
r('aria-label="Space weather AI for satellites">Space weather AI for satellites</h1>', 'aria-label="Satellite technology consulting">Satellite technology consulting</h1>')
r('Astrel forecasts solar storms for each satellite and acts on board. One storm in 2022 destroyed up to 40 Starlink satellites.', 'Ikisse Solutions helps satellite teams design, test and protect spacecraft, from flight software to solar storm planning.')
r('<a class="btn btn--primary" href="#contact">Request a demo</a><a class="btn btn--secondary" href="demo.html">Try the demo</a>', '<a class="btn btn--primary" href="#contact">Book a consultation</a><a class="btn btn--secondary" href="demo.html">Try the storm demo</a>')
r("Astrel's console warning of a solar storm and raising a satellite's orbit", 'Example mission review: a client asks about a solar storm and receives a recommendation')
r('<span><b>Vela-3</b> · Storm watch</span>', '<span><b>Mission review</b> · Example</span>')
r('<span>Low Earth orbit · 14:02 UTC</span>', '<span>Low Earth orbit cubesat</span>')
r('Search satellites', 'Search workstreams')
a = s.index('<div class="t is-on">'); b = s.index('<div class="convo">')
b = s.rindex('</div>', 0, b)
s = s[:a] + '''<div class="t is-on"><i style="background:#9fc0ff">SW</i><b>Space weather</b><time>Now</time><span>Storm response plan</span></div>
              <div class="t"><i style="background:#9fd3b5">FS</i><b>Flight software</b><time>Next</time><span>Fault recovery review</span></div>
              <div class="t"><i style="background:#f3c98b">OP</i><b>Operations</b><time>Later</time><span>Ground pass planning</span></div>
            ''' + s[b:]
r('Will the storm hurt Vela-3?', 'Can our cubesat ride out a G4 storm?')
r('Reading solar wind data and the drag model', 'Reviewing the orbit, drag model and safe mode')
r('A G4 storm arrives in 14 hours and drag will triple. I will raise the orbit by 6 km and power down the payload at the peak.<small>On board</small>', 'Your safe mode leaves the wide face into the flow. We suggest an edge-on attitude and a command list to upload before the storm.<small>Ikisse</small>')
r('<span>Approve</span><span>Review</span>', '<span>Accept</span><span>Discuss</span>')

# problems
r('Solar storms destroy satellites', 'Satellite problems we solve')
r('A storm heats and swells the upper atmosphere, drag jumps, and satellites sink faster than they can climb. In February 2022 that took up to 40 new Starlink satellites.', 'A satellite cannot be repaired by hand. Ikisse Solutions finds the weak points while they can still be fixed on the ground or by upload.')
r('<span class="rows__name">Drag</span><p>Storms swell the atmosphere and pull satellites down.</p>', '<span class="rows__name">Flight software</span><p>Fault handling, safe modes and updates that can be rolled back.</p>')
r('<span class="rows__name">Radiation</span><p>Charged particles flip memory bits and age electronics.</p>', '<span class="rows__name">Space weather</span><p>Drag and radiation plans for the storms your orbit will meet.</p>')
r('<span class="rows__name">Tracking</span><p>Orbits shift, so collision warnings go stale.</p>', '<span class="rows__name">Operations</span><p>Ground passes, alerts and procedures your team can follow.</p>')
r('See how Astrel responds', 'See the consulting services')

# services
r('Two jobs on board. <span class="muted">Both run with no ground link.</span>', 'Consulting services. <span class="muted">Scoped around your mission.</span>')
r('Astrel forecasts each storm per satellite', 'Ikisse reviews your flight software')
r('It turns solar wind data into a drag and radiation forecast for each orbit.', 'We read the code and the fault plan, then list what to fix first.')
r('astrel/obc', 'ikisse/review'); r('<span class="ui-meta">on board</span>', '<span class="ui-meta">example</span>')
s = s.replace('~/<span class="ui-term__up">vela/</span>obc', '~/<span class="ui-term__up">client/</span>sat')
r('astrel storm --watch', 'review --flight-sw')
r('4 of 4 feeds', '4 of 4 areas')
for x, y in [('solar/wind', 'faults/safe-mode'), ('geomag/kp', 'adcs/control'), ('orbit/drag', 'radio/downlink'), ('radiation/dose', 'power/budget')]:
    r(x, y)
r('14 h out', '1 to fix'); r('Kp 8', 'sound'); r('drag x3', '1 to fix'); r('>low</span>', '>sound</span>')
r('<span class="ui-term__key">Feeds</span><span class="ui-term__val">4 read</span><span class="ui-term__dim">(4)</span>', '<span class="ui-term__key">Areas</span><span class="ui-term__val">4 reviewed</span><span class="ui-term__dim">(4)</span>')
r('<span class="ui-term__key">Storm</span><span class="ui-term__val">G4 in 14 h</span><span class="ui-term__dim">(drag)</span>', '<span class="ui-term__key">Findings</span><span class="ui-term__val">2 to fix</span><span class="ui-term__dim">(ranked)</span>')
r('<b>Orbit raised</b><span class="ui-term__dim">in 0.9s</span>', '<b>Report ready</b>')
r('Astrel fits your flight stack', 'Ikisse works in your flight stack')
r('It builds into your own code, on Linux or an RTOS, in C++, Rust or Python.', 'Our advice fits your own code, on Linux or an RTOS, in C++, Rust or Python.')
r('"alt":"Astrel connects to Rust, C++, Python, Linux, Docker and GitHub.","center":{"label":"Astrel","icon":"text:As"}', '"alt":"Ikisse Solutions works with Rust, C++, Python, Linux, Docker and GitHub.","center":{"label":"Ikisse","icon":"text:Ik"}')

# why now
r('Solar maximum meets 10,000 satellites.', 'Why satellite teams need advice now.')

# process
r('Process from storm data to orbit', 'How a consulting project runs')
r('Each step runs on the satellite, so a storm cannot cut it off.', 'Three steps, each ending in something your team can use.')
r('<span class="rows__name">Forecast</span><p>Turn solar wind and magnetic data into drag and radiation risk.</p>', '<span class="rows__name">Scope</span><p>We agree on the mission, the risk that worries you and the outcome.</p>')
r('<span class="rows__name">Decide</span><p>Pick a response from your rules: raise the orbit, turn, or power down.</p>', '<span class="rows__name">Review</span><p>We study your design, code and procedures with your engineers.</p>')
r('<span class="rows__name">Act</span><p>Fly the response on board and log every reading behind it.</p>', '<span class="rows__name">Deliver</span><p>You get a written report with fixes in priority order.</p>')

# faq
r('Questions from operators', 'Questions from satellite teams')
a = s.index('<div class="faq__item">'); b = s.index('<div class="panel span-5 start-8">', a); b = s.rindex('</div>', a, b)
s = s[:a] + '''<div class="faq__item"><h3>Who does Ikisse Solutions work with?</h3><p>Satellite teams, from university cubesat groups to commercial operators.</p></div>
        <div class="faq__item"><h3>What does a consulting project deliver?</h3><p>A written report, ranked fixes and a working session with your engineers.</p></div>
        <div class="faq__item"><h3>Which storms does the planning cover?</h3><p>Geomagnetic storms, which take one to three days to arrive, and fast radiation events.</p></div>
        <div class="faq__item"><h3>How do we start a consultation?</h3><p>Book a consultation and tell us your mission and your biggest risk.</p></div>
      ''' + s[b:]

# close and footer
r('<h2 id="close-h">Request a demo</h2>', '<h2 id="close-h">Book a consultation</h2>')
r('We replay the 2022 storm against your orbit and show what Astrel would have done.', 'Tell us about your satellite. We start with the risk that matters most.')
r('mailto:hello@astrel.example?subject=Demo">Request a demo', 'mailto:hello@ikisse.example?subject=Consultation">Book a consultation')
r('Space weather AI that acts on board.', 'Consulting for satellite technologies.')
r('<h3>Product</h3>', '<h3>Company</h3>')
r('<a href="#autonomy">Problem</a></li><li><a href="#platform">Product</a>', '<a href="#autonomy">Problems</a></li><li><a href="#platform">Services</a>')
r('&copy; 2026 Astrel', '&copy; 2026 Ikisse Solutions')
assert 'Astrel' not in s, [m for m in re.findall('.{20}Astrel.{20}', s)]
save('index.html', s)

# demo page
s = load('demo.html')
r('<a class="logo" href="index.html"><b>A</b>Astrel</a>', '<a class="logo" href="index.html"><img src="assets/logo.png" alt="Ikisse Solutions" width="1425" height="177" style="height:20px;width:auto"></a>')
r('<title>Astrel demo: storm simulator for one satellite</title>', '<title>Ikisse Solutions: storm simulator for one satellite</title>')
r('watch one satellite with and without Astrel.', 'watch one satellite with and without a storm plan.')
r('with and without Astrel on board.', 'with and without a storm response plan.')
r('>Astrel on board</span>', '>Storm response plan</span>')
r('></i>With Astrel</span>', '></i>With a plan</span>'); r('></i>Without Astrel</span>', '></i>Without a plan</span>')
r('over 96 hours with and without Astrel', 'over 96 hours with and without a storm plan')
r('<small>Without Astrel</small>', '<small>Without a plan</small>'); r('<small>With Astrel</small>', '<small>With a plan</small>')
r('With Astrel on, the satellite', 'With the plan on, the satellite')
assert 'Astrel' not in s, re.findall('.{20}Astrel.{20}', s)
save('demo.html', s)
for p in ['credits.html']:
    t = load(p); save(p, t.replace('Astrel', 'Ikisse Solutions'))
save('favicon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#04060c"/><path d="M3 9h26L14 27l9-15H3z" fill="#fff"/></svg>\n')
print('ok')
