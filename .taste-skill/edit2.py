p='index.html'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert a in s, a[:70]; s=s.replace(a,b,1)
r('header.nav, main, footer { position: relative; z-index: 1; }','''.planet { position: fixed; inset: 0; width: 100vw; height: 100vh; z-index: 1; pointer-events: none; display: block; }
header.nav, main, footer { position: relative; z-index: 2; }
.hero .hero__window { background: none !important; }
.hero .hero__window::before, .hero .hero__window::after { display: none; }

/* intro loader */
#intro { position: fixed; inset: 0; z-index: 100; background: #04060c; color: #e9edf3; display: grid; place-items: center; transition: transform 1s cubic-bezier(.77, 0, .18, 1); }
#intro.is-done { transform: translateY(-100%); }
#intro .intro__mark { display: grid; justify-items: center; gap: 28px; font: 500 14px/1 var(--font-mono); letter-spacing: .08em; }
#intro .intro__logo { width: 64px; height: 64px; border-radius: 16px; background: var(--p-accent); color: #04060c; display: grid; place-items: center; font: 600 34px/1 var(--font-display); }
#intro .intro__num { font: 400 clamp(64px, 12vw, 160px)/1 var(--font-display); letter-spacing: -.05em; font-variant-numeric: tabular-nums; }
#intro .intro__line { width: min(320px, 60vw); height: 2px; background: rgb(255 255 255 / .14); overflow: hidden; }
#intro .intro__line i { display: block; height: 100%; background: var(--p-accent); transform: scaleX(0); transform-origin: left; }
html.is-intro { overflow: hidden; }

/* storm HUD, hero only */
#hud { position: fixed; left: 24px; bottom: 24px; z-index: 5; width: 232px; padding: 14px 16px; border-radius: 14px; background: rgb(8 12 22 / .72); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); box-shadow: 0 0 0 1px rgb(255 255 255 / .09); color: var(--p-ink); font-size: 13px; display: grid; gap: 10px; transition: opacity .4s, transform .4s; }
#hud.is-off { opacity: 0; transform: translateY(12px); pointer-events: none; }
#hud .hud__top { display: flex; justify-content: space-between; color: var(--p-muted); }
#hud .hud__lvl { font: 500 22px/1.1 var(--font-display); letter-spacing: -.02em; }
#hud.is-hot .hud__lvl { color: #7dffc4; }
#hud [data-seg] { display: grid; grid-template-columns: repeat(9, 1fr); gap: 3px; }
#hud [data-seg] i { height: 6px; border-radius: 2px; background: rgb(255 255 255 / .12); transition: background .3s; }
#hud [data-seg] i.on { background: var(--p-accent); }
#hud.is-hot [data-seg] i.on { background: #7dffc4; }
#hud .hud__row { display: flex; justify-content: space-between; font-family: var(--font-mono); color: var(--p-muted); }
@media (max-width: 1023px) { #hud { display: none; } }

/* cursor ring */
.cursor-ring { position: fixed; left: -18px; top: -18px; width: 36px; height: 36px; border-radius: 50%; border: 1.5px solid rgb(255 255 255 / .55); z-index: 99; pointer-events: none; opacity: 0; transition: opacity .3s, width .25s, height .25s, margin .25s, background .25s; mix-blend-mode: difference; }
.cursor-ring.on { opacity: 1; }
.cursor-ring.big { width: 64px; height: 64px; margin: -14px 0 0 -14px; background: rgb(255 255 255 / .12); }''')
r('<body>\n','''<body>
<div id="intro" aria-hidden="true"><div class="intro__mark"><span class="intro__logo">A</span><span class="intro__num" data-count>000</span><span class="intro__line"><i data-bar></i></span><span>ASTREL · SPACE WEATHER AI</span></div></div>
<aside id="hud" aria-label="Storm demo">
  <div class="hud__top"><span>Storm watch</span><span>Demo data</span></div>
  <div class="hud__lvl" data-level>Quiet</div>
  <div data-seg aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
  <div class="hud__row"><span data-kp>Kp 1</span><span data-clock>00:00:00 UTC</span></div>
</aside>
''')
r('<script src="assets/galaxy.js" defer></script>','<script src="assets/vendor/three.min.js"></script>\n<script src="assets/galaxy.js" defer></script>\n<script src="assets/planet.js" defer></script>\n<script src="assets/premium.js" defer></script>')
open(p,'w',encoding='utf-8').write(s); print('ok')
