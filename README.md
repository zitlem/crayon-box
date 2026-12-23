# Crayon Box

Clipart for [Flare](https://github.com/zitlem/flare), downloaded from inside the app.

## Adding to it

Put files in `art/<category>/`, run `python3 build.py`, and commit everything it changed.
Flare users get it with **Update clipart**; no new version of Flare is needed.

- **A new category:** make the folder. To name it in other languages or set its place among the
  buttons, add a line to `categories.json`. `"scene": true` makes its pieces fill the canvas;
  `"turned": true` shows the three-quarter view first.
- **Views of a piece:** `name--side.svg`, `name--back.svg`, `name--threequarter.svg`.
- **Textures:** PNG, JPEG or WebP files in a category marked `"kind": "texture"`.
- **Other kinds, such as 3D models:** give the category its own `kind`. Flare skips kinds it
  does not know, so adding one never breaks an older Flare.

The artwork was made with AI assistance. It is released into the public domain under
[CC0 1.0](LICENSE): use it for anything, no credit needed.
