// The 2D diagram of how the work packages fit together.
// A work package chip, a region of the diagram or a step opens a card beside that part of the
// diagram (a bottom sheet on phones) with its summary and leads. While the card is open the
// chosen part stays lit with a thick outline and the rest dims. Escape, the close button or a
// click elsewhere closes it, and focus goes back to what opened it.
const WP_PARTS = {
  wp1: ['interfaces', 'occupants', 'f-speak', 'b-wp1'],
  wp2: ['sensing', 'agents', 'f-sense', 'f-propose', 'b-wp2'],
  wp3: ['delib', 'f-act', 'b-wp3'],
  wp4: ['frame', 'building', 'sensing', 'agents', 'delib', 'interfaces', 'occupants', 'f-sense', 'f-propose', 'f-speak', 'f-act', 'b-wp1', 'b-wp2', 'b-wp3', 'f-out'],
  wp5: ['wp5', 'f-out'],
};
const STEP_PARTS = {
  sense: ['building', 'sensing', 'f-sense'],
  propose: ['agents', 'f-propose'],
  speak: ['occupants', 'interfaces', 'f-speak'],
  decide: ['delib', 'f-propose', 'f-speak'],
  act: ['delib', 'f-act', 'sensing', 'building'],
};

export function mountMap(root) {
  const svg = root.querySelector('svg');
  const stage = root.querySelector('.wpmap__stage');
  const card = root.querySelector('.wpmap__card');
  const close = card.querySelector('.wpmap__close');
  const parts = [...svg.querySelectorAll('[data-part]')];
  const chips = [...root.querySelectorAll('[data-wp-btn]')];
  const panels = [...card.querySelectorAll('[data-wp-panel]')];
  const steps = [...root.querySelectorAll('[data-step]')];
  const hits = [...svg.querySelectorAll('.wpmap__hit')];
  const phone = matchMedia('(max-width: 639px)');
  let open = null; // { wp, step }
  let opener = null;

  const light = (s) => {
    const names = s ? (s.step ? STEP_PARTS[s.step] : WP_PARTS[s.wp]) : null;
    root.classList.toggle('is-dim', !!names);
    root.dataset.sel = s ? s.wp : '';
    parts.forEach((p) => p.classList.toggle('is-lit', !!names && names.includes(p.dataset.part)));
    hits.forEach((h) => h.classList.toggle('is-on', !!s && !s.step && h.dataset.wp === s.wp));
    steps.forEach((o) => { const on = !!s && o.dataset.step === s.step; o.classList.toggle('is-on', on); o.setAttribute('aria-pressed', String(on)); });
    chips.forEach((b) => b.setAttribute('aria-pressed', String(!!s && b.dataset.wpBtn === s.wp)));
  };

  // put the card beside the chosen region, inside the stage
  const place = (wp) => {
    card.classList.toggle('is-sheet', phone.matches);
    if (phone.matches) { card.style.left = card.style.top = ''; return; }
    const hit = hits.find((h) => h.dataset.wp === wp);
    const sr = stage.getBoundingClientRect();
    const rr = hit.querySelector('rect').getBoundingClientRect();
    const cw = card.offsetWidth, ch = card.offsetHeight, pad = 12;
    let x = rr.right - sr.left + pad;
    if (x + cw > sr.width - pad) x = rr.left - sr.left - cw - pad; // no room on the right: go left
    if (x < pad) x = Math.min(Math.max(pad, rr.left - sr.left + (rr.width - cw) / 2), sr.width - cw - pad); // over the region
    let y = Math.max(pad, rr.top - sr.top + 24);
    y = Math.min(y, Math.max(pad, sr.height - ch - pad));
    card.style.left = `${Math.round(x)}px`; card.style.top = `${Math.round(y)}px`;
  };

  const show = (s, from) => {
    open = s; opener = from || opener;
    light(s);
    panels.forEach((p) => { p.hidden = p.dataset.wpPanel !== s.wp; });
    const label = chips.find((b) => b.dataset.wpBtn === s.wp)?.textContent.trim();
    card.setAttribute('aria-label', label || 'Work package');
    card.hidden = false;
    card.classList.remove('is-in'); void card.offsetWidth; card.classList.add('is-in');
    place(s.wp);
    card.focus({ preventScroll: true });
    if (!phone.matches) card.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  const hide = () => {
    if (!open) return;
    open = null; card.hidden = true; light(null);
    if (opener && document.contains(opener)) opener.focus({ preventScroll: true });
    opener = null;
  };
  const toggle = (s, from) => (open && open.wp === s.wp && open.step === s.step ? hide() : show(s, from));
  const activate = (el, s) => {
    el.addEventListener('click', () => toggle(s, el));
    if (el.tagName !== 'BUTTON') el.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(s, el); } });
  };

  chips.forEach((b) => activate(b, { wp: b.dataset.wpBtn }));
  hits.forEach((h) => activate(h, { wp: h.dataset.wp }));
  steps.forEach((o) => { o.setAttribute('role', 'button'); o.setAttribute('aria-pressed', 'false'); activate(o, { wp: o.dataset.stepWp, step: o.dataset.step }); });
  close.addEventListener('click', hide);
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && open) hide(); });
  document.addEventListener('pointerdown', (e) => {
    if (!open) return;
    const t = e.target;
    if (card.contains(t) || chips.some((b) => b.contains(t)) || hits.some((h) => h.contains(t)) || steps.some((o) => o.contains(t))) return;
    hide();
  });
  addEventListener('resize', () => { if (open) place(open.wp); });

  // dots stop for people who ask for less motion
  const mq = matchMedia('(prefers-reduced-motion: reduce)');
  const motion = () => { if (svg.pauseAnimations) (mq.matches ? svg.pauseAnimations() : svg.unpauseAnimations()); };
  mq.addEventListener?.('change', motion);
  motion();
  light(null);
}
