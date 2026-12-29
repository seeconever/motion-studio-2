---
name: motion-studio-2
description: Builds a short film or loop with code in four passes, sketch, colour, light and final, and looks at rendered frames after every pass before moving on. Use when the user asks for an animated scene, 2D or 3D loop, cartoon, product ad, explainer, logo animation, launch film or shader portrait made with code, or when an existing one looks flat, messy or generated and nobody can say why. Helps to pick one of 20 GitHub repos for the hardest part. Not for cutting footage that is already shot, and not for AI video generators.
license: MIT
---

# Motion Studio 2

Most weak shots are not badly rendered. They are badly drawn, and then someone spent hours on the render.
So build the shot four times, each time with one question. **Do not start a pass while the one before it fails.**

| Pass | The question | What is on screen | What is not allowed yet |
|---|---|---|---|
| 1. Sketch | Is it clear what this is and where to look? | lines and flat paper, real sizes, real camera, the whole movement | colour, light, texture |
| 2. Colour | Does the eye land on the right thing? | flat fills only | gradients, shadows, glow |
| 3. Light | Do I believe the space? | grey things, light and shadow | colour, texture |
| 4. Final | Does it hold up at 100%? | everything together, then texture, air, grain, sound | new objects, new camera |

Movement belongs to pass 1. If the sketch is boring to watch, the final will be boring too.

## Rules that always hold

- **Look at the pictures.** Render, open the file, say what you see. Code that looks right is not a check.
- **One clock.** The same `t` gives the same frame. No `Date`, no unseeded random, nothing that depends on the frame before.
- **One scene, four ways to draw it.** Never build four separate scenes, they drift apart.
- **Name the weakest thing, fix that one, look again.** Not five things at once.
- **Ask before you install or download anything.** Say the name, why, the rough size and the licence.
- **Invent your subject.** No real brands, no famous characters, no copy of somebody's clip.
- **Tell the truth at the end:** what was rendered, at what size, what still looks weak.

## Start: six lines

Write these before any code. Fill gaps yourself and say what you chose. Ask only when the answer changes the size, the length or the money.

```text
Shot:    one sentence, with something that is different at the end
Hero:    the one thing people remember, and how big it is in the frame
Frame:   size, fps, length, loop or not
Camera:  where it stands, one move and the reason for it
Colour:  three main colours as hex, and who owns the strongest one
Light:   where it comes from, what stays dark
```

Then decide what is hardest in this shot and look for **one** repo that solves it in [references/repos.md](references/repos.md).
A second repo only if it does a different job. If plain canvas, SVG or three.js can do it, take none.

## The page

Copy `${CLAUDE_SKILL_DIR}/assets/stage.html` into the project and look at it first: keys 1, 2, 3, 4 switch the passes.
It is a small lighthouse scene in plain canvas. Keep its structure and replace `scene(t)`.
With three.js, Pixi or SVG keep the same contract, the scripts depend on it:

```js
window.studio = {
  width: 1280, height: 800, fps: 30, duration: 8,
  passes: ['sketch', 'colour', 'light', 'final'],
  ready: Promise.resolve(),           // models, fonts and textures are loaded
  seek(t, pass) { /* draw exactly this moment in this pass */ }
}
```

For three.js the four passes are material swaps on one scene: line edges on paper, `MeshBasicMaterial` in flat colours,
one grey `MeshStandardMaterial` with the real lights, then the real materials.

If the work happens in Blender, Manim, Remotion or OpenToonz, there is no page. Keep the four passes anyway:
render the same three moments after each pass and look at them.

## Look

```bash
python "${CLAUDE_SKILL_DIR}/scripts/passes.py" index.html --pass sketch --out out/1
```

It writes three stills and `sheet.jpg`. Open the sheet. Without `--pass` you get all passes under each other, which shows at once where the shot broke.
The script needs Python, Playwright, Pillow and Chrome. It tells you what is missing.

### Pass 1, sketch

- Cover the title and the text. Can a stranger say what it is in two seconds?
- Make the picture 160 px wide. Is the hero still the first thing you see?
- Fill the hero with black. Does the outline still read?
- Watch the whole movement once. Is there a moment where something changes? Is there a rest before it?
- Check the edges. Nothing important touches the frame, nothing hides under the text.

### Pass 2, colour

- Squint, or blur the still. The strongest colour must sit on the hero.
- Count the main colours. More than four means two of them are doing the same job.
- Turn it grey. Hero and background need different brightness, not only a different hue.
- Far things move toward the colour of the air. Near things are darker or stronger.

### Pass 3, light

- Point at the main light. Every shadow must agree with it.
- Things that touch the ground need a dark contact line, or they float.
- One side of every form is darker. If all sides are equal, it is still flat.
- Something may be lost in the dark. If you can see everything, there is no light yet.
- Only things that make light are allowed to glow.

### Pass 4, final

- Look at a 100% crop of the hero, a hand, an edge, the text. Do the surfaces have scale: scratches, fibre, uneven gloss?
- Put it next to the sketch. Is the sketch still visible in the composition, or did effects cover it?
- Remove one effect. If nobody would miss it, leave it out.
- Last: air, a little grain, a small camera drift. They finish a good shot and do not save a bad one.

More checks for faces, crowds, type, water and loops: [references/checks.md](references/checks.md).
Numbers for timing, weight and springs: [references/motion.md](references/motion.md).

## If it still looks wrong, go back one pass

| You see | The problem lives in |
|---|---|
| "I don't know where to look" | sketch or colour |
| "It looks like a toy" | sketch: real sizes, lens, camera height |
| "It looks like a sticker on a background" | light: contact shadow, air colour |
| "Everything is glowing and it's still dull" | light: too many sources, nothing dark |
| "It looks like plastic" | final: same gloss everywhere |
| "It's pretty and I'm bored" | sketch: nothing changes in the movement |

Do not fix a sketch problem with grain, bloom or a faster camera.

## Film it

```bash
python "${CLAUDE_SKILL_DIR}/scripts/passes.py" index.html --video out/shot.mp4
python "${CLAUDE_SKILL_DIR}/scripts/motion.py" out/shot.mp4 --loop
```

`motion.py` finds dead time, sudden jumps and loops that do not close. Leave out `--loop` if the film ends.
A jump on a cut is fine, a jump inside a shot is a mistake. Look at the frames around the time it prints.

Add `--build` to the first command to get the version where the passes sweep over each other. People love to see that one. Check the loop on the plain version, the one with the passes never closes.

Sound comes after the picture is locked: one bed, the 3 to 6 hits you can see, one of them the biggest. Keep the peak under -1 dB.
Use only sounds you made or are allowed to use.

## Hand over

Send the film, the page and the sheet with all four passes. Then five short lines: size and length, repos used with their licence,
what was invented, what was checked, the weakest thing that is left.
