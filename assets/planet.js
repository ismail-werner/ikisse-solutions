/* Hero planet: a dotted Earth rising over the page, a solar-wind stream that bends round it, aurora
   rings that flare when a storm passes and a satellite on a tilted orbit. Three.js (r128, global THREE).
   The planet scrolls away with the page. Exposes window.__storm (0 to 1) for the HUD. */
(() => {
  if (!window.THREE) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cv = document.createElement('canvas');
  cv.className = 'planet'; cv.setAttribute('aria-hidden', 'true');
  document.body.prepend(cv);
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: cv, alpha: true, antialias: true }); } catch (e) { cv.remove(); return; }
  renderer.setClearColor(0x000000, 0);
  const scene = new THREE.Scene();
  const FOV = 22, CAMZ = 20;
  const cam = new THREE.PerspectiveCamera(FOV, 1, 1, 100); cam.position.z = CAMZ;
  const root = new THREE.Group(); scene.add(root);          // scaled so 1 unit = one planet radius
  const spin = new THREE.Group(); root.add(spin); spin.rotation.x = .42; spin.rotation.z = -.18;

  const noise = `
    float h(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
    float n(vec3 x){ vec3 i=floor(x), f=fract(x); f=f*f*(3.-2.*f);
      return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),
                 mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z); }
    float fbm(vec3 p){ float a=.5, s=0.; for(int i=0;i<4;i++){ s+=a*n(p); p*=2.1; a*=.5; } return s; }`;
  const U = { uTime: { value: 0 }, uStorm: { value: 0 }, uSun: { value: new THREE.Vector3(.8, .5, .6).normalize() } };

  // dark disc under the dots
  const base = new THREE.Mesh(new THREE.SphereGeometry(.995, 64, 64), new THREE.MeshBasicMaterial({ color: 0x050912 }));
  spin.add(base);

  // dotted surface: rows of dots, wider dots on land
  const dots = new THREE.Mesh(new THREE.SphereGeometry(1, 128, 96), new THREE.ShaderMaterial({
    uniforms: U, transparent: true, depthWrite: false,
    vertexShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vP;
      void main(){ vUv=uv; vP=normalize(position); vN=normalize(mat3(modelMatrix)*normal);
        gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `${noise} uniform vec3 uSun; uniform float uStorm; varying vec2 vUv; varying vec3 vN; varying vec3 vP;
      void main(){
        float rows=420.; float st=sin(3.14159*vUv.y); float cols=max(floor(rows*2.*st),4.);
        vec2 g=vec2(vUv.x*cols, vUv.y*rows); vec2 f=fract(g)-.5; float d=length(f);
        float land=fbm(vP*2.3+4.7); float isLand=smoothstep(.5,.56,land);
        float r=mix(.17,.4,isLand); float a=smoothstep(r,r-.1,d);
        float lit=dot(normalize(vN),uSun); float day=smoothstep(-.1,.45,lit);
        vec3 ocean=vec3(.1,.3,.6), ground=vec3(.45,.85,1.);
        vec3 col=mix(ocean,ground,isLand)*(.3+day*1.15);
        col+=vec3(.2,.9,.7)*uStorm*smoothstep(.55,.95,vP.y)*.8;
        float rim=pow(1.-abs(normalize(vN).z),2.);
        gl_FragColor=vec4(col+rim*.15, a*(.28+day*.72)); }`
  }));
  spin.add(dots);

  // atmosphere glow
  const atmo = new THREE.Mesh(new THREE.SphereGeometry(1.045, 64, 64), new THREE.ShaderMaterial({
    uniforms: U, transparent: true, side: THREE.BackSide, blending: THREE.AdditiveBlending, depthWrite: false,
    vertexShader: `varying vec3 vN; void main(){ vN=normalize(normalMatrix*normal); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform float uStorm; varying vec3 vN;
      void main(){ float i=pow(max(.0,.62-dot(vN,vec3(0,0,1.))),4.)*1.5; vec3 c=mix(vec3(.25,.65,1.),vec3(.3,1.,.75),uStorm); gl_FragColor=vec4(c,1.)*i*(.55+uStorm*.6); }`
  }));
  root.add(atmo);

  // aurora curtains over both poles
  const aurora = new THREE.ShaderMaterial({
    uniforms: U, transparent: true, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false,
    vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `${noise} uniform float uTime; uniform float uStorm; varying vec2 vUv;
      void main(){ float w=fbm(vec3(vUv.x*14.+uTime*.25, vUv.y*2., uTime*.1));
        float v=smoothstep(0.,.15,vUv.y)*pow(1.-vUv.y,1.6);
        vec3 c=mix(vec3(.2,1.,.7),vec3(.4,.8,1.),vUv.y);
        gl_FragColor=vec4(c, v*w*(.25+uStorm*1.5)); }`
  });
  [[1, 1], [-1, 1]].forEach(([s]) => {
    const lat = 1.18, ring = Math.cos(lat) * 1.02;
    const c = new THREE.Mesh(new THREE.CylinderGeometry(ring * 1.02, ring, .2, 120, 1, true), aurora);
    c.position.y = Math.sin(lat) * 1.02 * s; if (s < 0) c.rotation.x = Math.PI; spin.add(c);
  });

  // satellite, its orbit and trail
  const orbit = new THREE.Group(); orbit.rotation.set(.9, .3, -.5); root.add(orbit);
  const oLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints(Array.from({ length: 129 }, (_, i) => new THREE.Vector3(Math.cos(i / 128 * 6.2832), 0, Math.sin(i / 128 * 6.2832)))),
    new THREE.LineBasicMaterial({ color: 0x5ab9fc, transparent: true, opacity: .28 }));
  orbit.add(oLine);
  const sat = new THREE.Mesh(new THREE.SphereGeometry(.018, 12, 12), new THREE.MeshBasicMaterial({ color: 0xffffff }));
  orbit.add(sat);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow('rgba(140,210,255,'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
  halo.scale.set(.2, .2, 1); sat.add(halo);

  // solar wind: particles that stream in and slide round the planet
  const NP = innerWidth < 700 ? 900 : 2200;
  const pos = new Float32Array(NP * 3), vel = new Float32Array(NP * 3), seed = new Float32Array(NP);
  const dir = new THREE.Vector3(-.8, -.55, -.12).normalize(), side = new THREE.Vector3(.55, -.8, 0).normalize();
  function spawn(i, first) {
    const b = (Math.random() * 2 - 1) * 2.4, t = first ? Math.random() * 9 : 7 + Math.random() * 2;
    const o = dir.clone().multiplyScalar(-t).addScaledVector(side, b); o.z = (Math.random() - .5) * 1.6;
    pos.set([o.x, o.y, o.z], i * 3);
    const sp = .8 + Math.random() * .8; vel.set([dir.x * sp, dir.y * sp, dir.z * sp], i * 3); seed[i] = Math.random();
  }
  for (let i = 0; i < NP; i++) spawn(i, true);
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const wind = new THREE.Points(pg, new THREE.PointsMaterial({ map: glow('rgba(255,215,150,'), size: .07, transparent: true, opacity: .75, blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true }));
  root.add(wind);

  // sun glow, upper right
  const sun = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow('rgba(255,200,120,'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .8 }));
  scene.add(sun);

  function glow(rgb) {
    const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
    const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
    g.addColorStop(0, rgb + '1)'); g.addColorStop(.25, rgb + '.4)'); g.addColorStop(1, rgb + '0)');
    x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c);
  }

  let W, H, upp, S, visH, mx = 0, my = 0, tx = 0, ty = 0, sy = 0;
  function size() {
    W = innerWidth; H = innerHeight;
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.75)); renderer.setSize(W, H, false);
    cam.aspect = W / H; cam.updateProjectionMatrix();
    visH = 2 * CAMZ * Math.tan(FOV * Math.PI / 360); upp = visH / H;
    S = Math.max(W * .78, 440) * upp;
  }
  addEventListener('resize', size); size();
  addEventListener('pointermove', (e) => { tx = e.clientX / W - .5; ty = e.clientY / H - .5; }, { passive: true });

  const clock = new THREE.Clock(); let t = 0, vis = true;
  function frame() {
    if (window.__paused) return requestAnimationFrame(frame);
    const dt = Math.min(.05, clock.getDelta()); t += dt;
    const storm = Math.pow(Math.max(0, Math.sin(t * .5 - .6)), 2); window.__storm = storm;
    U.uTime.value = t; U.uStorm.value = storm;
    mx += (tx - mx) * .04; my += (ty - my) * .04; sy += (scrollY - sy) * .12;
    vis = sy < H * 1.7;
    cv.style.visibility = vis ? 'visible' : 'hidden';
    cv.style.opacity = 1 - .85 * Math.min(1, Math.max(0, sy) / (H * .7)); // fade behind body text
    if (vis) {
      const topY = visH / 2 - (innerWidth < 700 ? .7 : .66) * visH;
      root.scale.setScalar(S);
      root.position.set(mx * .5, topY - S + sy * upp * .75, 0);
      spin.rotation.y += dt * (.05 + storm * .06 + Math.min(.4, Math.abs(scrollY - sy) * .004));
      spin.rotation.x = .42 + my * .12;
      sun.position.set(visH * .5 * cam.aspect * .8, visH * .4 + sy * upp * .35, -6); sun.scale.setScalar(visH * 1.1);
      // satellite: drag pulls it down in a storm, then it is lifted back
      const r = 1.3 - storm * .06, a = t * .55;
      sat.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); oLine.scale.setScalar(r);
      // solar wind
      for (let i = 0; i < NP; i++) {
        const k = i * 3, sp = 1 + storm * 2.4; let x = pos[k], y = pos[k + 1], z = pos[k + 2];
        const d = Math.hypot(x, y, z);
        if (d < 1.28) { const m = (1.28 - d) * 6; vel[k] += x / d * m * dt * 10; vel[k + 1] += y / d * m * dt * 10; vel[k + 2] += z / d * m * dt * 10; }
        const l = Math.hypot(vel[k], vel[k + 1], vel[k + 2]) || 1, cap = (.9 + seed[i]) * sp;
        if (l > cap) { vel[k] *= cap / l; vel[k + 1] *= cap / l; vel[k + 2] *= cap / l; }
        pos[k] = x + vel[k] * dt * 1.4; pos[k + 1] = y + vel[k + 1] * dt * 1.4; pos[k + 2] = z + vel[k + 2] * dt * 1.4;
        if (d > 11 || (d < 1.02)) spawn(i, false);
      }
      pg.attributes.position.needsUpdate = true;
      wind.material.opacity = .55 + storm * .4;
      renderer.render(scene, cam);
    }
    if (!reduce) requestAnimationFrame(frame);
  }
  if (reduce) { frame(); addEventListener('scroll', frame, { passive: true }); } else requestAnimationFrame(frame);
})();
