/* HBC building scene: a cut-away building whose rooms, occupants and building agents
   move from centralised control (stage 0), through the two-way performance gap (stage 1),
   to Human–Building Coordination (stage 2). One WebGL context per mounted canvas.
   mount(canvas, { mode: 'hero' | 'story', getStage: () => number }) */
import * as THREE from '../vendor/three.module.min.js';

const C = {
  bg: 0x0b1626,
  line: 0x5d7aa3,
  slab: 0x1b2c47,
  glass: 0x1a3358,
  eth: 0x215caf,
  delft: 0x00a6d6,
  human: 0xf2a33a,
  alarm: 0xe0503c,
  calm: 0x2fb39a,
  hub: 0x9fb3cf,
};

const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const smooth = (t) => t * t * (3 - 2 * t);
const lerp = (a, b, t) => a + (b - a) * t;

export function mount(canvas, opts = {}) {
  const mode = opts.mode || 'hero';
  const getStage = opts.getStage || (() => 2);
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' });
  } catch (e) {
    canvas.closest('[data-scene-frame]')?.classList.add('scene--still');
    return null;
  }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.setClearColor(0x000000, 0);

  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(C.bg, 22, 46);
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 100);

  scene.add(new THREE.AmbientLight(0xbfd4ff, 0.55));
  const key = new THREE.DirectionalLight(0xffffff, 1.1);
  key.position.set(8, 14, 10);
  scene.add(key);
  const rim = new THREE.DirectionalLight(0x00a6d6, 0.6);
  rim.position.set(-10, 6, -8);
  scene.add(rim);

  const world = new THREE.Group();
  scene.add(world);

  // ---- the building: 3 floors x 3 rooms, cut open at the front
  const FLOORS = 3, ROOMS = 3, RW = 2.4, RH = 1.6, RD = 2.6;
  const W = ROOMS * RW, H = FLOORS * RH;
  const ox = -W / 2;
  const edgeMat = new THREE.LineBasicMaterial({ color: C.line, transparent: true, opacity: 0.7 });
  const slabMat = new THREE.MeshStandardMaterial({ color: C.slab, roughness: 0.85, metalness: 0.05 });

  for (let f = 0; f <= FLOORS; f++) {
    const slab = new THREE.Mesh(new THREE.BoxGeometry(W + 0.3, 0.12, RD + 0.3), slabMat);
    slab.position.set(0, f * RH, 0);
    world.add(slab);
  }
  // back wall and side walls as faint glass
  const wallMat = new THREE.MeshStandardMaterial({ color: C.glass, transparent: true, opacity: 0.35, side: THREE.DoubleSide, roughness: 0.3 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(W, H), wallMat);
  back.position.set(0, H / 2, -RD / 2);
  world.add(back);
  for (const sx of [-1, 1]) {
    const side = new THREE.Mesh(new THREE.PlaneGeometry(RD, H), wallMat);
    side.rotation.y = Math.PI / 2;
    side.position.set(sx * W / 2, H / 2, 0);
    world.add(side);
  }
  // roof pitch (a nod to the LivingLab houses)
  const roofShape = new THREE.Shape();
  roofShape.moveTo(-W / 2 - 0.15, 0); roofShape.lineTo(0, 1.3); roofShape.lineTo(W / 2 + 0.15, 0); roofShape.lineTo(-W / 2 - 0.15, 0);
  const roofGeo = new THREE.ExtrudeGeometry(roofShape, { depth: RD + 0.3, bevelEnabled: false });
  roofGeo.translate(0, 0, -(RD + 0.3) / 2);
  const roof = new THREE.LineSegments(new THREE.EdgesGeometry(roofGeo), edgeMat);
  roof.position.y = H + 0.06;
  world.add(roof);

  // rooms: a tinted volume, edges, an occupant, a room agent
  const rooms = [];
  const occGeo = new THREE.CapsuleGeometry(0.14, 0.34, 4, 10);
  const headGeo = new THREE.SphereGeometry(0.12, 16, 12);
  const agentGeo = new THREE.IcosahedronGeometry(0.13, 1);
  for (let f = 0; f < FLOORS; f++) {
    for (let r = 0; r < ROOMS; r++) {
      const cx = ox + RW * (r + 0.5), cy = f * RH + RH / 2;
      const vol = new THREE.Mesh(
        new THREE.BoxGeometry(RW - 0.08, RH - 0.16, RD - 0.08),
        new THREE.MeshBasicMaterial({ color: C.eth, transparent: true, opacity: 0.08, depthWrite: false })
      );
      vol.position.set(cx, cy, 0);
      world.add(vol);
      const edges = new THREE.LineSegments(new THREE.EdgesGeometry(vol.geometry), edgeMat);
      edges.position.copy(vol.position);
      world.add(edges);

      const person = new THREE.Group();
      const skin = new THREE.MeshStandardMaterial({ color: C.human, emissive: C.human, emissiveIntensity: 0.25, roughness: 0.6 });
      const body = new THREE.Mesh(occGeo, skin);
      body.position.y = 0.31;
      const head = new THREE.Mesh(headGeo, skin);
      head.position.y = 0.7;
      person.add(body, head);
      const px = cx + (r % 2 ? 0.45 : -0.45) * (f % 2 ? -1 : 1);
      person.position.set(px, f * RH + 0.06, 0.35 - (r * 0.2));
      world.add(person);

      const agent = new THREE.Mesh(agentGeo, new THREE.MeshStandardMaterial({ color: C.delft, emissive: C.delft, emissiveIntensity: 0.9, roughness: 0.3 }));
      agent.position.set(cx + (px > cx ? -0.55 : 0.55), f * RH + RH - 0.42, -0.6);
      world.add(agent);

      rooms.push({ vol, person, skin, agent, f, r, phase: Math.random() * Math.PI * 2 });
    }
  }

  // building-system agents beside the building: thermal, air, light, energy
  const sysAgents = [];
  const sysPos = [[-W / 2 - 1.3, 1.1, 0.6], [-W / 2 - 1.3, 3.4, -0.4], [W / 2 + 1.3, 1.6, -0.2], [W / 2 + 1.3, 3.9, 0.5]];
  for (const p of sysPos) {
    const m = new THREE.Mesh(new THREE.OctahedronGeometry(0.22, 0), new THREE.MeshStandardMaterial({ color: C.eth, emissive: C.delft, emissiveIntensity: 0.6, flatShading: true }));
    m.position.set(...p);
    world.add(m);
    sysAgents.push(m);
  }

  // the central hub above the roof
  const hub = new THREE.Mesh(new THREE.SphereGeometry(0.42, 32, 24), new THREE.MeshStandardMaterial({ color: C.hub, emissive: C.eth, emissiveIntensity: 0.5, roughness: 0.35 }));
  hub.position.set(0, H + 2.6, 0);
  world.add(hub);
  const hubRing = new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.02, 8, 64), new THREE.MeshBasicMaterial({ color: C.hub, transparent: true, opacity: 0.6 }));
  hubRing.rotation.x = Math.PI / 2;
  hubRing.position.copy(hub.position);
  world.add(hubRing);

  // links: hub -> every room agent (centralised) and a mesh among agents + occupants (coordination)
  const makeLink = (a, b, color) => {
    const geo = new THREE.BufferGeometry().setFromPoints([a.clone(), b.clone()]);
    const mat = new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0 });
    const line = new THREE.Line(geo, mat);
    world.add(line);
    return { a: a.clone(), b: b.clone(), mat, line };
  };
  const hubLinks = rooms.map((rm) => makeLink(hub.position, rm.agent.position, C.hub));
  sysAgents.forEach((s) => hubLinks.push(makeLink(hub.position, s.position, C.hub)));

  const meshLinks = [];
  rooms.forEach((rm, i) => {
    const head = rm.person.position.clone().add(new THREE.Vector3(0, 0.7, 0));
    meshLinks.push({ ...makeLink(head, rm.agent.position, C.human), kind: 'human' });
    const right = rooms.find((o) => o.f === rm.f && o.r === rm.r + 1);
    const up = rooms.find((o) => o.f === rm.f + 1 && o.r === rm.r);
    if (right) meshLinks.push({ ...makeLink(rm.agent.position, right.agent.position, C.delft), kind: 'machine' });
    if (up) meshLinks.push({ ...makeLink(rm.agent.position, up.agent.position, C.delft), kind: 'machine' });
  });
  sysAgents.forEach((s) => {
    let best = null, bd = 1e9;
    rooms.forEach((rm) => { const d = rm.agent.position.distanceTo(s.position); if (d < bd) { bd = d; best = rm; } });
    meshLinks.push({ ...makeLink(s.position, best.agent.position, C.delft), kind: 'machine' });
  });

  // pulses travelling along links
  const pulseGeo = new THREE.SphereGeometry(0.055, 10, 8);
  const pulses = [];
  const addPulses = (links, n, color, both) => {
    for (let i = 0; i < n; i++) {
      const L = links[i % links.length];
      const m = new THREE.Mesh(pulseGeo, new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0 }));
      world.add(m);
      pulses.push({ L, m, t: Math.random(), speed: 0.25 + Math.random() * 0.35, dir: both && i % 2 ? -1 : 1, group: links === hubLinks ? 'hub' : 'mesh', color });
    }
  };
  addPulses(hubLinks, hubLinks.length * 2, C.hub, false);
  addPulses(meshLinks.filter((l) => l.kind === 'machine'), 26, C.delft, true);
  addPulses(meshLinks.filter((l) => l.kind === 'human'), 18, C.human, true);

  // ground grid
  const grid = new THREE.GridHelper(40, 40, 0x24406a, 0x16263f);
  grid.material.transparent = true;
  grid.material.opacity = 0.5;
  grid.position.y = -0.06;
  world.add(grid);

  // camera framing
  const target = new THREE.Vector3(0, H / 2 + 0.9, 0);
  let aspect = 1;
  const resize = () => {
    const w = canvas.clientWidth || 1, h = canvas.clientHeight || 1;
    renderer.setSize(w, h, false);
    aspect = w / h;
    camera.aspect = aspect;
    camera.updateProjectionMatrix();
  };
  resize();
  new ResizeObserver(() => { resize(); frame(performance.now()); }).observe(canvas);

  let px = 0, py = 0;
  if (mode === 'hero') {
    addEventListener('pointermove', (e) => { px = e.clientX / innerWidth - 0.5; py = e.clientY / innerHeight - 0.5; }, { passive: true });
  }

  const tmpC = new THREE.Color();
  const cAlarm = new THREE.Color(C.alarm), cCalm = new THREE.Color(C.calm), cEth = new THREE.Color(C.eth);
  const cGrey = new THREE.Color(0x8a94a3), cHuman = new THREE.Color(C.human);

  function frame(time) {
    const t = time / 1000;
    const s = clamp(getStage(), 0, 2);
    const gap = s <= 1 ? smooth(clamp(s)) : 1 - smooth(clamp(s - 1));      // 0 -> 1 -> 0
    const coord = smooth(clamp(s - 1));                                       // 0 .. 1 in the last stage
    const central = 1 - coord;

    // camera: slow orbit; in the story the camera drifts with the stage
    const dist = aspect < 0.8 ? 27 : aspect < 1.2 ? 22 : 20;
    const baseAng = mode === 'hero' ? 0.62 + Math.sin(t * 0.12) * 0.18 + px * 0.25 : 0.5 + s * 0.22;
    const elev = mode === 'hero' ? 0.32 - py * 0.12 : 0.28 + 0.06 * Math.sin(s);
    camera.position.set(Math.sin(baseAng) * dist * Math.cos(elev), target.y + Math.sin(elev) * dist, Math.cos(baseAng) * dist * Math.cos(elev));
    const look = target.clone();
    if (aspect > 1.2) look.x -= mode === 'hero' ? 2.6 : 2.2; // keep the building right of the words
    if (aspect <= 1.2) look.y += mode === 'hero' ? (aspect < 0.8 ? 4.2 : 5.2) : -1.6; // phones and tablets: hero building under the words, story building above them
    camera.lookAt(look);

    hub.scale.setScalar(Math.max(0.001, central));
    hubRing.scale.setScalar(Math.max(0.001, central) * (1 + 0.08 * Math.sin(t * 2)));
    hub.position.y = H + 2.6 + Math.sin(t * 1.3) * 0.08;
    hubRing.position.y = hub.position.y;
    hubRing.material.opacity = 0.6 * central;

    hubLinks.forEach((l) => { l.mat.opacity = 0.45 * central; });
    meshLinks.forEach((l) => { l.mat.opacity = (l.kind === 'human' ? 0.75 : 0.55) * coord; });

    rooms.forEach((rm) => {
      // room tint: blue (neutral) -> flickering red/amber (gap) -> calm teal (coordination)
      const flick = 0.5 + 0.5 * Math.sin(t * 3 + rm.phase * 3);
      const isHot = (rm.f + rm.r) % 2 === 0;
      tmpC.copy(cEth).lerp(isHot ? cAlarm : cHuman, gap * (0.6 + 0.4 * flick)).lerp(cCalm, coord * 0.85);
      rm.vol.material.color.copy(tmpC);
      rm.vol.material.opacity = 0.08 + gap * 0.18 * (0.5 + 0.5 * flick) + coord * 0.08;
      // occupants: grey "data points" when centralised, full colour when they take part
      const part = coord;
      rm.skin.color.copy(cGrey).lerp(cHuman, 0.25 + 0.75 * part);
      rm.skin.emissive.copy(rm.skin.color);
      rm.skin.emissiveIntensity = 0.1 + 0.4 * part;
      rm.person.position.y = rm.f * RH + 0.06 + (part > 0.5 ? Math.max(0, Math.sin(t * 2 + rm.phase)) * 0.03 : 0);
      rm.agent.rotation.y = t * 0.8 + rm.phase;
      rm.agent.scale.setScalar(1 + 0.15 * Math.sin(t * 2.4 + rm.phase) * coord);
    });
    sysAgents.forEach((m, i) => { m.rotation.y = t * 0.6 + i; m.rotation.x = t * 0.3; });

    pulses.forEach((p) => {
      const vis = p.group === 'hub' ? central : coord;
      p.t += (reduced() ? 0 : 1) * p.speed * 0.016;
      if (p.t > 1) p.t -= 1;
      const u = p.dir > 0 ? p.t : 1 - p.t;
      p.m.position.lerpVectors(p.L.a, p.L.b, u);
      p.m.material.opacity = vis * Math.sin(Math.PI * p.t) * 0.95;
    });

    world.rotation.y = mode === 'hero' ? 0 : 0;
    renderer.render(scene, camera);
  }

  let raf = 0, visible = true, running = false;
  const loop = (time) => { frame(time); raf = visible && !reduced() ? requestAnimationFrame(loop) : 0; running = !!raf; };
  const start = () => { if (!running) { running = true; raf = requestAnimationFrame(loop); } };
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; if (visible) start(); }, { rootMargin: '100px' }).observe(canvas);
  frame(performance.now());
  canvas.closest('[data-scene-frame]')?.classList.add('scene--live');
  start();
  return { render: () => frame(performance.now()), start };
}
