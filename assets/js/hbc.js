// Mounts the 3D building in the hero and the scroll story, and drives the story's chapters.
import { mount } from './hbc-scene.js';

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

// The 3D model of the five work packages.
const wp3d = document.querySelector('[data-wp3d]');
if (wp3d) import('./hbc-wp3d.js').then((m) => m.mountWP(wp3d)).catch(() => wp3d.classList.add('wp3d--still'));
