# HBC project website (draft)

Static site: open `index.html` through any web server (for example `python3 -m http.server` in this folder, then http://localhost:8000). The 3D scenes need a server, not a double-click on the file.

Pages: index (3D hero and scroll story), team, work-packages, news, publications, contact.

## Editing
- Text, people, work packages, news and publications live in `_source/build.py`. Edit there, then run `python3 _source/build.py` from this folder to regenerate the HTML pages.
- Styles: `assets/hbc.css` (project styles) on top of the design-taste-frontend kit (`assets/system.css`, `motion/`, `layout/`).
- 3D building: `assets/js/hbc-scene.js` (three.js r170 in `assets/vendor`).
- Portraits: `assets/people/<name>.jpg`, 320x400. Benjamin Nott has no public photo yet: add `assets/people/nott.jpg` and remove `photo=False` in build.py.

## Skill
The design-taste-frontend skill is installed in `.agents/skills/design-taste-frontend` (with a `.claude/skills` link), so Claude Code sessions in this folder can use it.
