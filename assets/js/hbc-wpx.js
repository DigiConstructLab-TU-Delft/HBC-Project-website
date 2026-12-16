// Work packages page: a selector of the five work packages and one card for the chosen one.
// Without this script all five cards stay stacked. Links to work-packages.html#wp1 .. #wp5 pick
// that work package and scroll to it; choosing one updates the address.
export function mountWpx(root) {
  const tabs = [...root.querySelectorAll('[data-wpx-tab]')];
  const cards = [...root.querySelectorAll('[data-wpx-panel]')];
  const bar = root.querySelector('.wpx__tabs');
  const ids = tabs.map((t) => t.dataset.wpxTab);
  const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.classList.add('wpx--live');
  let current = null;

  const select = (id, { focus = false, hash = false, scroll = false } = {}) => {
    if (!ids.includes(id)) id = ids[0];
    tabs.forEach((t) => {
      const on = t.dataset.wpxTab === id;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
      // on phones the chips scroll sideways: bring the chosen one into the row without moving the page
      if (on && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = Math.max(0, bar.scrollLeft + t.getBoundingClientRect().left - bar.getBoundingClientRect().left - 16);
    });
    cards.forEach((c) => {
      const on = c.dataset.wpxPanel === id;
      c.hidden = !on;
      if (on && current !== id) { c.classList.remove('is-in'); void c.offsetWidth; c.classList.add('is-in'); }
    });
    current = id;
    if (hash && location.hash !== `#${id}`) history.replaceState(null, '', `#${id}`);
    if (scroll) root.scrollIntoView({ block: 'start', behavior: reduced() ? 'auto' : 'smooth' });
  };

  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t.dataset.wpxTab, { hash: true }));
    t.addEventListener('keydown', (e) => {
      const next = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      let j = null;
      if (next) j = (i + next + tabs.length) % tabs.length;
      if (e.key === 'Home') j = 0;
      if (e.key === 'End') j = tabs.length - 1;
      if (j === null) return;
      e.preventDefault();
      select(tabs[j].dataset.wpxTab, { focus: true, hash: true });
    });
  });

  const fromHash = (scroll) => {
    const id = location.hash.slice(1);
    if (ids.includes(id)) select(id, { scroll });
    else if (!current) select(ids[0]);
  };
  addEventListener('hashchange', () => fromHash(true));
  fromHash(false);
  // the browser's own jump to #wpN happened before the cards were folded, so jump again
  if (ids.includes(location.hash.slice(1))) {
    const jump = () => root.scrollIntoView({ block: 'start' });
    requestAnimationFrame(jump);
    // images and the diagram above can still change the page's height while it loads
    if (document.readyState !== 'complete') addEventListener('load', () => requestAnimationFrame(jump), { once: true });
  }
}
