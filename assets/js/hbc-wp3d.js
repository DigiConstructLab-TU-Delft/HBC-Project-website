/* How the work packages fit together, drawn as the HBC architecture in 3D.
   Left to right: the physical building, sensing and actuation
   (the BMS and structure-as-a-sensor), the cognitive multi-agent system (WP2), the
   deliberation layer (WP3), the interfaces (WP1) and the occupants. WP4 is the block that holds
   all of it in the ETH lab; the integrated system then flows on to WP5, the LivingLab.
   Pulses show the loop: sensing feeds the agents, agents and occupants send proposals and
   preferences to deliberation, and the decision flows back to the space agent and the BMS.
   Drag to turn, hover or click a part (or a button) to read its work package. */
import * as THREE from '../vendor/three.module.min.js';

const C = {
  human: 0xf2a33a, machine: 0x00a6d6, eth: 0x215caf, line: 0x5d7aa3, calm: 0x2fb39a,
  staas: 0xc9d96a, delib: 0xbcd3f2, white: 0xe8eef6, floor: 0x0f1d33,
};
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

const LANES = [
  { x: -9, label: 'Physical building' },
  { x: -5, label: 'Sensing and actuation' },
  { x: 0.2, label: 'Cognitive agents' },
  { x: 4.8, label: 'Deliberation' },
  { x: 7.6, label: 'Interfaces' },
  { x: 10.2, label: 'Occupants' },
];

// region each work package covers: [xMin, xMax, zMin, zMax, height]
const REGION = {
  wp4: [-11.0, 11.8, -5.1, 5.1, 5.6],
  wp5: [13.8, 19.4, -2.9, 2.9, 3.2],
  wp2: [-6.3, 2.6, -4.1, 3.9, 3.8],
  wp3: [4.1, 5.5, -4.3, 4.3, 4.6],
  wp1: [6.4, 11.3, -3.6, 3.6, 3.0],
};
const TAG_AT = { wp4: [-8.6, 5.4, 4.9], wp5: [16.6, 3.2, 0], wp2: [0.2, 3.9, 0], wp3: [4.8, 4.9, 0], wp1: [8.9, 3.3, 0] };

export function mountWP(root) {
  const canvas = root.querySelector('canvas');
  const labels = root.querySelector('.wp3d__labels');
  const buttons = [...root.querySelectorAll('[data-wp-btn]')];
  const panels = [...root.querySelectorAll('[data-wp-panel]')];

  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' }); }
  catch (e) { root.classList.add('wp3d--still'); return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.setClearColor(0x000000, 0);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 200);
  scene.add(new THREE.AmbientLight(0xbfd4ff, 0.65));
  const key = new THREE.DirectionalLight(0xffffff, 1.0); key.position.set(4, 14, 10); scene.add(key);
  const rim = new THREE.DirectionalLight(C.machine, 0.6); rim.position.set(-10, 5, -8); scene.add(rim);

  const world = new THREE.Group();
  scene.add(world);

  const std = (c, e = 0.25, extra = {}) => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: e, roughness: 0.45, ...extra });
  const glass = (c, o = 0.18) => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: 0.25, transparent: true, opacity: o, roughness: 0.2, depthWrite: false });
  const edges = (geo, c, o = 0.8) => new THREE.LineSegments(new THREE.EdgesGeometry(geo), new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: o }));
  const pick = { wp1: [], wp2: [], wp3: [], wp4: [], wp5: [] };
  const add = (wp, ...objs) => { objs.forEach((o) => { world.add(o); if (wp) pick[wp].push(o); }); };

  // floor and lane separators
  const floor = new THREE.Mesh(new THREE.BoxGeometry(24, 0.08, 9.6), new THREE.MeshStandardMaterial({ color: C.floor, roughness: 0.9 }));
  floor.position.set(0.6, -0.05, 0); world.add(floor);
  [-7, -2.9, 3.4, 6.2, 9.0].forEach((x) => {
    const pts = [];
    for (let z = -4.6; z < 4.6; z += 0.5) pts.push(new THREE.Vector3(x, 0.01, z), new THREE.Vector3(x, 0.01, z + 0.25));
    world.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: C.line, transparent: true, opacity: 0.45 })));
  });

  // ---------- physical building (spaces 1 to 3)
  {
    const storeys = 3, h = 1.25;
    for (let i = 0; i < storeys; i++) {
      const g = new THREE.BoxGeometry(2.2, h, 3.0);
      const box = new THREE.Mesh(g, glass(0x6f8fbf, 0.1)); box.position.set(-9, 0.08 + h / 2 + i * h, 0);
      const e = edges(g, 0x9db5d8, 0.75); e.position.copy(box.position);
      const slab = new THREE.Mesh(new THREE.BoxGeometry(2.35, 0.07, 3.15), std(0x1b2c47, 0.1)); slab.position.set(-9, 0.08 + i * h, 0);
      add(null, box, e, slab);
    }
    const roof = new THREE.Mesh(new THREE.ConeGeometry(1.95, 0.8, 4), std(0x22385a, 0.1)); roof.rotation.y = Math.PI / 4; roof.position.set(-9, 0.08 + storeys * h + 0.4, 0);
    add(null, roof);
  }

  // ---------- WP4: the whole system integrated in one block (the ETH ZCBS lab)
  {
    const [x0, x1, z0, z1, h] = [-10.8, 11.6, -4.9, 4.9, 5.4];
    const g = new THREE.BoxGeometry(x1 - x0, h, z1 - z0);
    const shell = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: 0x8fc3ff, transparent: true, opacity: 0.035, depthWrite: false, side: THREE.BackSide }));
    shell.position.set((x0 + x1) / 2, h / 2, (z0 + z1) / 2);
    const e = edges(g, 0x8fc3ff, 0.55); e.position.copy(shell.position);
    world.add(shell, e);
    // a rim on the floor makes the block easy to select
    const rimMat = std(0x8fc3ff, 0.5, { transparent: true, opacity: 0.75 });
    const rims = [
      [x1 - x0, 0.22, (x0 + x1) / 2, z1], [x1 - x0, 0.22, (x0 + x1) / 2, z0],
    ].map(([w, d, x, z]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, 0.1, d), rimMat); m.position.set(x, 0.05, z); return m; });
    const sides = [x0, x1].map((x) => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.1, z1 - z0), rimMat); m.position.set(x, 0.05, 0); return m; });
    add('wp4', ...rims, ...sides);
  }

  // ---------- WP5: the LivingLab, where the integrated system goes next
  const bands = [];
  {
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.7, 0.14, 48), std(0x14324a, 0.15)); pad.position.set(16.6, 0.07, 0);
    add('wp5', pad);
    [[-0.9, -0.8, 1.2], [1.0, 0.7, 1.0], [0.9, -1.3, 0.8]].forEach(([dx, dz, s]) => {
      const hg = new THREE.BoxGeometry(1.2 * s, 1.0 * s, 1.1 * s);
      const house = new THREE.Mesh(hg, std(0x2a4a6a, 0.15)); house.position.set(16.6 + dx, 0.14 + 0.5 * s, dz);
      const he = edges(hg, C.calm, 0.9); he.position.copy(house.position);
      const roof = new THREE.Mesh(new THREE.ConeGeometry(0.95 * s, 0.6 * s, 4), std(C.calm, 0.3)); roof.rotation.y = Math.PI / 4; roof.position.set(16.6 + dx, 0.14 + 1.0 * s + 0.3 * s, dz);
      const win = new THREE.Mesh(new THREE.PlaneGeometry(0.3 * s, 0.3 * s), new THREE.MeshBasicMaterial({ color: 0xffd89a })); win.position.set(16.6 + dx, 0.14 + 0.5 * s, dz + 0.56 * s);
      add('wp5', house, he, roof, win);
    });
    const tree = new THREE.Mesh(new THREE.ConeGeometry(0.35, 1.0, 10), std(C.calm, 0.2)); tree.position.set(18.3, 0.65, 1.2);
    add('wp5', tree);
  }

  // ---------- sensing and actuation: BMS (front) and structure-as-a-sensor (back)
  const bmsPos = new THREE.Vector3(-5, 1.25, 1.4);
  const staasPos = new THREE.Vector3(-5, 0.35, -1.9);
  {
    const g = new THREE.BoxGeometry(1.7, 2.3, 2.0);
    const bms = new THREE.Mesh(g, glass(C.calm, 0.16)); bms.position.copy(bmsPos);
    const e = edges(g, C.calm, 0.9); e.position.copy(bmsPos);
    const panelA = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.75, 0.06), std(C.calm, 0.5)); panelA.position.set(-5, 1.85, 2.42);
    const panelB = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.75, 0.06), std(C.calm, 0.3)); panelB.position.set(-5, 0.85, 2.42);
    add('wp2', bms, e, panelA, panelB);
    const slab = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.16, 2.0), std(C.staas, 0.35)); slab.position.copy(staasPos);
    add('wp2', slab);
  }
  // vibration wave on the structure-as-a-sensor slab
  const wave = [];
  for (let i = 0; i < 14; i++) {
    const d = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), new THREE.MeshBasicMaterial({ color: 0xf4ffb0 }));
    d.position.set(-5.85 + i * 0.13, 0.5, -1.9); world.add(d); wave.push(d);
  }

  // ---------- cognitive agents (WP2)
  const agentMat = std(C.machine, 0.45);
  const agent = (x, y, z, r = 0.42) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 0), agentMat); m.position.set(x, y, z); add('wp2', m); return m; };
  const space = agent(-1.6, 1.4, 0.7, 0.58);
  const thermal = agent(0.6, 2.3, 2.3);
  const lighting = agent(1.9, 1.5, 0.7);
  const occupancy = agent(0.6, 0.8, -0.9);
  const energy = agent(1.2, 1.2, -3.0, 0.5);
  const kg = (x, y, z) => {
    const g = new THREE.Group(); g.position.set(x, y, z);
    const pts = [];
    for (let i = 0; i < 9; i++) {
      const a = (i / 9) * Math.PI * 2, r = 0.45 + (i % 3) * 0.12;
      const p = new THREE.Vector3(Math.cos(a) * r, Math.sin(a * 2) * 0.18, Math.sin(a) * r);
      const n = new THREE.Mesh(new THREE.SphereGeometry(0.07, 10, 8), std(0xffe2a8, 0.5)); n.position.copy(p); g.add(n); pts.push(p);
    }
    const seg = [];
    pts.forEach((p, i) => { seg.push(p, pts[(i + 1) % pts.length]); if (i % 2 === 0) seg.push(p, pts[(i + 4) % pts.length]); });
    g.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(seg), new THREE.LineBasicMaterial({ color: 0xffe2a8, transparent: true, opacity: 0.5 })));
    add('wp2', g); return g;
  };
  const spaceKG = kg(-1.7, 2.9, 2.2);
  const buildingKG = kg(-1.0, 1.2, -3.1);

  // ---------- deliberation (WP3)
  {
    const g = new THREE.BoxGeometry(0.32, 4.2, 8.4);
    const wall = new THREE.Mesh(g, glass(C.delib, 0.2)); wall.position.set(4.8, 2.1, 0);
    const e = edges(g, C.delib, 0.85); e.position.copy(wall.position);
    add('wp3', wall, e);
  }

  // ---------- interfaces (WP1) and occupants
  const lanesZ = [2.6, 0, -2.6];
  {
    const tablet = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.8, 1.1), std(C.human, 0.25)); tablet.position.set(7.6, 1.3, 2.6);
    const panel = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.45, 0.95), std(C.human, 0.25)); panel.position.set(7.6, 1.3, 0);
    const knob = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.03, 8, 24), std(0xffffff, 0.4)); knob.rotation.y = Math.PI / 2; knob.position.set(7.53, 1.3, -0.2);
    const mic = new THREE.Mesh(new THREE.CapsuleGeometry(0.16, 0.35, 4, 12), std(C.human, 0.3)); mic.position.set(7.6, 1.45, -2.6);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.9, 8), std(C.human, 0.2)); stem.position.set(7.6, 0.6, -2.6);
    const frameGeo = new THREE.BoxGeometry(1.1, 2.6, 7.6);
    const frame = new THREE.LineSegments(new THREE.EdgesGeometry(frameGeo), new THREE.LineDashedMaterial({ color: C.human, dashSize: 0.18, gapSize: 0.12, transparent: true, opacity: 0.7 }));
    frame.computeLineDistances(); frame.position.set(7.6, 1.3, 0);
    add('wp1', tablet, panel, knob, mic, stem, frame);
    const skin = std(C.human, 0.35);
    lanesZ.forEach((z) => {
      const b = new THREE.Mesh(new THREE.CapsuleGeometry(0.2, 0.55, 4, 12), skin); b.position.set(10.2, 0.6, z);
      const h = new THREE.Mesh(new THREE.SphereGeometry(0.18, 18, 14), skin); h.position.set(10.2, 1.2, z);
      add('wp1', b, h);
    });
  }

  // ---------- flows
  const flows = [];
  const flow = (a, b, color, lift = 0.6, n = 3, speed = 0.22) => {
    const mid = a.clone().lerp(b, 0.5); mid.y += lift;
    const curve = new THREE.QuadraticBezierCurve3(a.clone(), mid, b.clone());
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 40, 0.018, 6, false), new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.35 }));
    world.add(tube);
    const dots = [];
    for (let i = 0; i < n; i++) {
      const d = new THREE.Mesh(new THREE.SphereGeometry(0.075, 10, 8), new THREE.MeshBasicMaterial({ color }));
      world.add(d); dots.push({ d, t: i / n });
    }
    flows.push({ curve, dots, speed });
  };
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const P = (m) => m.position.clone();
  // building -> sensing
  flow(V(-7.9, 1.4, 0.9), V(-5.85, 1.0, 1.6), C.calm, 0.5);
  flow(V(-7.9, 0.4, -0.9), V(-5.9, 0.4, -1.9), C.staas, 0.4);
  // sensing -> space agent, knowledge graph loop
  flow(V(-4.15, 1.0, 1.2), P(space), C.calm, 0.5);
  flow(V(-4.1, 0.4, -1.8), P(space), C.staas, 0.6);
  flow(P(space), P(spaceKG), 0xffe2a8, 0.3, 2);
  flow(P(buildingKG), P(energy), 0xffe2a8, 0.3, 2);
  // agents collaborate around space 1
  flow(P(space), P(thermal), C.machine, 0.4, 2);
  flow(P(thermal), P(lighting), C.machine, 0.4, 2);
  flow(P(lighting), P(occupancy), C.machine, 0.4, 2);
  flow(P(occupancy), P(space), C.machine, 0.4, 2);
  // proposals -> deliberation
  [thermal, lighting, occupancy, energy].forEach((m) => flow(P(m), V(4.6, m.position.y + 0.3, m.position.z), C.machine, 0.5, 3, 0.26));
  // occupants -> interfaces -> deliberation (preferences)
  lanesZ.forEach((z) => { flow(V(9.9, 1.0, z), V(7.75, 1.3, z), C.human, 0.3, 2); flow(V(7.45, 1.3, z), V(5.0, 1.6, z * 0.95), C.human, 0.4, 3, 0.26); });
  // decision back to the space agent and out through the BMS
  flow(V(4.6, 0.35, -0.2), V(-1.4, 0.85, 0.7), 0xffffff, 0.15, 3, 0.2);
  flow(V(-2.2, 1.6, 0.9), V(-4.15, 1.85, 1.6), 0xffffff, 0.4, 2);
  flow(V(-5.85, 1.85, 1.6), V(-7.9, 2.4, 0.6), 0xffffff, 0.5, 2);

  // integrated system moves from the lab block to the LivingLab
  {
    const a = new THREE.Vector3(11.7, 1.6, 0), b = new THREE.Vector3(13.7, 1.2, 0);
    const curve = new THREE.QuadraticBezierCurve3(a, a.clone().lerp(b, 0.5).add(new THREE.Vector3(0, 0.3, 0)), b);
    world.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 30, 0.07, 10, false), new THREE.MeshBasicMaterial({ color: C.calm, transparent: true, opacity: 0.6 })));
    const head = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.5, 16), new THREE.MeshBasicMaterial({ color: C.calm }));
    head.position.copy(b); head.rotation.z = -Math.PI / 2 - 0.2; world.add(head);
    const dots = [];
    for (let i = 0; i < 4; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffffff })); world.add(d); dots.push({ d, t: i / 4 }); }
    flows.push({ curve, dots, speed: 0.35 });
  }

  // ---------- highlight boxes per work package
  const glow = {};
  Object.entries(REGION).forEach(([id, [x0, x1, z0, z1, h]]) => {
    const g = new THREE.BoxGeometry(x1 - x0, h, z1 - z0);
    const box = new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: C.white, transparent: true, opacity: 0 }));
    box.position.set((x0 + x1) / 2, h / 2 + 0.02, (z0 + z1) / 2);
    const tint = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), new THREE.MeshBasicMaterial({ color: C.eth, transparent: true, opacity: 0, depthWrite: false }));
    tint.rotation.x = -Math.PI / 2; tint.position.set((x0 + x1) / 2, 0.015, (z0 + z1) / 2);
    world.add(box, tint);
    glow[id] = { box, tint };
  });

  // ---------- interaction
  const ids = ['wp1', 'wp2', 'wp3', 'wp4', 'wp5'];
  const narrow = () => camera.aspect < 1.1;
  let yaw = 0, pitch = 0.82, auto = true, drag = null, hover = null, selected = null, userYaw = 0;
  const pickMap = new Map();
  ids.forEach((id) => pick[id].forEach((o) => o.traverse((m) => { if (m.isMesh) pickMap.set(m, id); })));
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2();

  const select = (id, fromUser = true) => {
    selected = id;
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.wpBtn === id)));
    panels.forEach((p) => { p.hidden = p.dataset.wpPanel !== id; });
    if (fromUser) auto = false;
  };
  buttons.forEach((b) => b.addEventListener('click', () => select(b.dataset.wpBtn)));

  const pickAt = (e) => {
    const r = canvas.getBoundingClientRect();
    ptr.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ptr, camera);
    const hit = ray.intersectObjects([...pickMap.keys()], false)[0];
    return hit ? pickMap.get(hit.object) : null;
  };
  canvas.addEventListener('pointerdown', (e) => { drag = { x: e.clientX, y: e.clientY, yaw: userYaw, pitch, moved: false }; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', (e) => {
    if (drag) {
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (Math.abs(dx) + Math.abs(dy) > 4) { drag.moved = true; auto = false; }
      userYaw = Math.max(-1.1, Math.min(1.1, drag.yaw - dx * 0.006));
      pitch = Math.min(1.2, Math.max(0.2, drag.pitch + dy * 0.004));
    } else {
      hover = pickAt(e); canvas.style.cursor = hover ? 'pointer' : 'grab';
    }
  });
  canvas.addEventListener('pointerup', (e) => { if (drag && !drag.moved) { const id = pickAt(e); if (id) select(id); } drag = null; });
  canvas.addEventListener('pointerleave', () => { hover = null; });

  // html labels: work packages (from the page) and layer names (made here)
  const tags = {};
  ids.forEach((id) => { const t = labels.querySelector(`[data-wp-tag="${id}"]`); if (t) tags[id] = t; });
  const layerTags = LANES.map((l) => {
    const el = document.createElement('span'); el.className = 'wp3d__layer'; el.textContent = l.label; labels.appendChild(el);
    return { el, pos: new THREE.Vector3(l.x, 0, 4.5) };
  });
  const v = new THREE.Vector3();

  const resize = () => {
    const w = canvas.clientWidth || 1, h = canvas.clientHeight || 1;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  };
  resize();
  new ResizeObserver(() => { resize(); frame(performance.now()); }).observe(canvas);

  const look = new THREE.Vector3(4.2, 2.2, 0);
  let last = performance.now();
  function frame(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    const t = now / 1000;
    const still = reduced();
    const base = narrow() ? 0.62 : 0;
    yaw = base + userYaw + (auto && !still ? Math.sin(t * 0.18) * 0.1 : 0);
    const dist = narrow() ? 56 : camera.aspect < 1.6 ? 45 : 30.5;
    camera.position.set(look.x + Math.sin(yaw) * Math.cos(pitch) * dist, look.y + Math.sin(pitch) * dist, look.z + Math.cos(yaw) * Math.cos(pitch) * dist);
    camera.lookAt(look);

    ids.forEach((id) => {
      const on = id === selected ? 1 : id === hover ? 0.55 : 0;
      const g = glow[id];
      g.box.material.opacity += (on * 0.9 - g.box.material.opacity) * 0.15;
      g.tint.material.opacity += (on * 0.22 - g.tint.material.opacity) * 0.15;
    });
    if (!still) {
      [space, thermal, lighting, occupancy, energy].forEach((m, i) => { m.rotation.y = t * (0.5 + i * 0.12); m.rotation.x = t * 0.3; });
      spaceKG.rotation.y = t * 0.4; buildingKG.rotation.y = -t * 0.4;
      wave.forEach((d, i) => { d.position.y = 0.5 + Math.sin(t * 6 - i * 0.7) * 0.09; });
      flows.forEach((f) => f.dots.forEach((p) => { p.t = (p.t + dt * f.speed) % 1; }));
    }
    flows.forEach((f) => f.dots.forEach((p) => { f.curve.getPoint(p.t, p.d.position); }));

    renderer.render(scene, camera);

    const W = canvas.clientWidth, H = canvas.clientHeight;
    const toScreen = (p) => { v.copy(p).applyMatrix4(world.matrixWorld).project(camera); return [((v.x + 1) / 2) * W, ((1 - v.y) / 2) * H]; };
    ids.forEach((id) => {
      const tag = tags[id]; if (!tag) return;
      const [x, y] = toScreen(new THREE.Vector3(...TAG_AT[id]));
      tag.style.transform = `translate(${x}px, ${y}px) translate(-50%, -100%)`;
      tag.classList.toggle('is-on', id === selected);
    });
    layerTags.forEach(({ el, pos }) => {
      const [x, y] = toScreen(pos);
      el.style.transform = `translate(${x}px, ${y}px) translate(-50%, 0)`;
    });
  }

  let raf = 0, visible = true;
  const loop = (now) => { frame(now); raf = visible && !reduced() ? requestAnimationFrame(loop) : 0; };
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; if (visible && !raf) raf = requestAnimationFrame(loop); }, { rootMargin: '100px' }).observe(canvas);
  select('wp2', false);
  frame(performance.now());
  root.classList.add('wp3d--live');
}
