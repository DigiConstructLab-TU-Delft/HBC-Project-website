// Mounts the 3D building in the hero and the scroll story, and drives the story's chapters.
// the page's ?v= (the build's version) also goes on every module this file loads, so no browser keeps an old copy
const V = new URL(import.meta.url).search;
const { mount } = await import(`./hbc-scene.js${V}`);

const heroCanvas = document.querySelector('[data-hbc-hero] canvas');
if (heroCanvas) mount(heroCanvas, { mode: 'hero', getStage: () => 2 });

const story = document.querySelector('[data-hbc-story]');
if (story) {
  const track = story.querySelector('.story__track');
  const steps = [...story.querySelectorAll('.story__step')];
  const bar = story.querySelector('.story__bar');
  let stage = 0;
  const read = () => {
    const r = track.getBoundingClientRect();
    const span = Math.max(1, r.height - innerHeight);
    const p = Math.min(1, Math.max(0, -r.top / span));
    stage = p * 2.4 - 0.2; // a short rest at each end
    const on = stage < 0.55 ? 0 : stage < 1.45 ? 1 : 2;
    steps.forEach((s, i) => s.classList.toggle('is-on', i === on));
    bar?.style.setProperty('--p', p.toFixed(3));
    api?.render();
  };
  const api = mount(story.querySelector('canvas'), { mode: 'story', getStage: () => stage });
  addEventListener('scroll', read, { passive: true });
  addEventListener('resize', read);
  read();
}

// The 2D diagram of how the five work packages fit together.
const wpmap = document.querySelector('[data-wpmap]');
if (wpmap) import(`./hbc-wpmap.js${V}`).then((m) => m.mountMap(wpmap));

// Work packages page: selector and one card at a time.
const wpx = document.querySelector('[data-wpx]');
if (wpx) import(`./hbc-wpx.js${V}`).then((m) => m.mountWpx(wpx));
