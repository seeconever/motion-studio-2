# 20 repos, one for each hard part

Pick **one** for the thing that is hardest in the shot. Read only the entry you picked, then open its README: commands and licences change.
Ask the user before you install. Checked on 29 December 2026.

| The hard part | Repo |
|---|---|
| a 3D scene inside a React page, with state and events | [React Three Fiber](#react-three-fiber) |
| real tree shapes with a trunk you can art direct | [EZ-Tree](#ez-tree) |
| page layout, type and spacing that do not look like a template | [Taste Skill](#taste-skill) |
| patterns, noise fields, playful 2D sketches | [p5.js](#p5js) |
| distance fields, skin, water and soft shadows in one shader | [Shader Skills](#shader-skills) |
| bones and a first walk for a model without any | [Mesh2Motion](#mesh2motion) |
| a known cartoon or explainer style with its timing | [Claude Animation Skills](#claude-animation-skills) |
| colouring, levels and camera for drawn frames | [OpenToonz](#opentoonz) |
| materials, light and checks for work in Blender | [Blender Skills](#blender-skills) |
| one prop from one picture | [TRELLIS.2](#trellis2) |
| the plan and recording of one long camera move | [OneTake](#onetake) |
| folded card, hinges, pop-ups in a page | [Papercraft](#papercraft) |
| a calm free voice on your own computer | [Kokoro](#kokoro) |
| a short film with several scenes and a story | [Cinecode](#cinecode) |
| numbers, formulas and graphs that turn into each other | [Manim](#manim) |
| a narrated explainer in a finished drawing style | [Explainer Video](#explainer-video) |
| choosing product shots and joining them | [Video Shotcraft](#video-shotcraft) |
| springs and gestures in a page or React app | [Motion](#motion) |
| type driven launch films with a clear cut plan | [Cinetic](#cinetic) |
| films from React, many versions of one film | [Remotion](#remotion) |

## React Three Fiber

Write a whole 3D scene like a web page. [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber), licence: MIT

- Take it for a 3D scene inside a React page, with state and events.
- Leave it when there is no React project. Plain three.js has fewer moving parts.
- Good to know: Drive every frame from `studio.seek`: set `frameloop="never"` and call `advance` yourself.

```text
npm install three @react-three/fiber
```

## EZ-Tree

Real trees from a few sliders. [dgreenheck/ez-tree](https://github.com/dgreenheck/ez-tree), licence: MIT

- Take it for real tree shapes with a trunk you can art direct.
- Leave it when the tree is far away. A flat card is enough there.
- Good to know: Runs in three.js. Shape the trunk with few leaves, add leaves last.

```text
npm i @dgreenheck/ez-tree
```

## Taste Skill

Stops Claude from making template slop. [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), licence: MIT

- Take it for page layout, type and spacing that do not look like a template.
- Leave it when the job is only the animation.
- Good to know: It is a skill with written rules, not a library.

```text
npx skills add Leonxlnx/taste-skill --skill "design-taste-frontend"
```

## p5.js

Patterns that move, drawn in code. [processing/p5.js](https://github.com/processing/p5.js), licence: LGPL-2.1

- Take it for patterns, noise fields, playful 2D sketches.
- Leave it when you need 3D light or thousands of sprites.
- Good to know: Call `noLoop()` and draw from `t`. Set `randomSeed` and `noiseSeed`.

```text
npm install p5
```

## Shader Skills

Skin, water and light shaders for your agent. [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills), licence: MIT

- Take it for distance fields, skin, water and soft shadows in one shader.
- Leave it when you can model it faster than you can write it as math.
- Good to know: The installer wants Node 22.20 or later, the tools want Python 3.

```text
npx skills add gokayfem/shader-skills
```

## Mesh2Motion

Drop in a model, it gets bones and a walk. [Mesh2Motion/mesh2motion-app](https://github.com/Mesh2Motion/mesh2motion-app), licence: MIT, its 3D assets CC0

- Take it for bones and a first walk for a model without any.
- Leave it when the character has more than the usual arms and legs, or needs acting.
- Good to know: Runs in the browser. The export is a start, the weight is your job.

```text
git clone https://github.com/Mesh2Motion/mesh2motion-app.git && cd mesh2motion-app && npm install && npm run dev
```

## Claude Animation Skills

16 animation styles Claude can copy. [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills), licence: MIT

- Take it for a known cartoon or explainer style with its timing.
- Leave it when you want a style of your own.
- Good to know: macOS or Linux with ffmpeg, Node 18+, Python 3.9+. Only part of it runs on Windows.

```text
git clone https://github.com/artemnovitckii/claude-animation-skills.git ~/claude-animation-skills
```

## OpenToonz

Free studio for real 2D cartoons. [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz), licence: modified BSD, some parts have own terms

- Take it for colouring, levels and camera for drawn frames.
- Leave it when everything is vector and lives in a browser.
- Good to know: A desktop app. Bring numbered PNG files with transparency.

```text
https://opentoonz.github.io/ (download the app, then open the exported frames)
```

## Blender Skills

Teaches Claude how Blender pros work. [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills), licence: MIT

- Take it for materials, light and checks for work in Blender.
- Leave it when Blender is not installed and nobody asked for it.
- Good to know: Needs Blender. The background runner needs Python 3.9+.

```text
/plugin marketplace add EL4CTEO/blender-skills
/plugin install blender-agent-skills@blender-agent-skills
```

## TRELLIS.2

One picture in, a 3D object out. [microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2), licence: MIT, some dependencies have own terms

- Take it for one prop from one picture.
- Leave it when you need clean parts for animation, or the object is simple.
- Good to know: Python, CUDA and a large NVIDIA card. Clean the mesh before you light it.

```text
git clone -b main https://github.com/microsoft/TRELLIS.2.git --recursive
```

## OneTake

One camera move, zero cuts. [feitangyuan/onetake](https://github.com/feitangyuan/onetake), licence: PolyForm Noncommercial 1.0.0

- Take it for the plan and recording of one long camera move.
- Leave it when the work is paid. That needs their Pro licence.
- Good to know: Python with Playwright, numpy, scipy and Pillow.

```text
git clone https://github.com/feitangyuan/onetake.git ~/.claude/skills/onetake
```

## Papercraft

Pop-up paper worlds from one prompt. [xikhar/papercraft](https://github.com/xikhar/papercraft), licence: MIT

- Take it for folded card, hinges, pop-ups in a page.
- Leave it when paper is only a texture in your shot.
- Good to know: Show the thickness of the sheet, that is what sells it.

```text
npx skills add xikhar/papercraft
```

## Kokoro

Free voice that runs on your laptop. [hexgrad/kokoro](https://github.com/hexgrad/kokoro), licence: Apache-2.0

- Take it for a calm free voice on your own computer.
- Leave it when you need a real person's voice. Do not imitate one.
- Good to know: 82 million parameters. Windows also needs espeak-ng. Make the voice first, cut the picture to it.

```text
pip install "kokoro>=0.9.4" soundfile
```

## Cinecode

Short films made only from code. [sarpstar/cinecode](https://github.com/sarpstar/cinecode), licence: MIT

- Take it for a short film with several scenes and a story.
- Leave it when one loop without a story.
- Good to know: Node 22+, Python 3.9+, ffmpeg and Chrome. Large parts of the README are in Turkish.

```text
git clone https://github.com/sarpstar/cinecode.git ~/.claude/skills/cinecode
```

## Manim

Numbers that move like 3Blue1Brown. [3b1b/manim](https://github.com/3b1b/manim), licence: MIT

- Take it for numbers, formulas and graphs that turn into each other.
- Leave it when there is one number. Type it.
- Good to know: This is ManimGL, not the community version. Python 3.10+, ffmpeg, OpenGL, LaTeX only for formulas.

```text
pip install manimgl
```

## Explainer Video

100+ viral YouTube styles, ready to copy. [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video), licence: MIT

- Take it for a narrated explainer in a finished drawing style.
- Leave it when you have no checked facts yet.
- Good to know: Some voices use paid services. Ask before you use one.

```text
npx skills add doorlessai/explainer-video
```

## Video Shotcraft

124 product shots Claude can build. [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft), licence: Apache-2.0

- Take it for choosing product shots and joining them.
- Leave it when the product has nothing to show in motion.
- Good to know: Built on Remotion, so the Remotion licence counts too. Tested on macOS, Linux with notes.

```text
npx skills add Vincentwei1021/video-shotcraft
```

## Motion

Buttons and cards that feel alive. [motiondivision/motion](https://github.com/motiondivision/motion), licence: MIT

- Take it for springs and gestures in a page or React app.
- Leave it when you render frame by frame. Use the spring from motion.md.
- Good to know: Real time by nature. Record it, or set the values from `t`.

```text
npm install motion
```

## Cinetic

Launch films directed by your agent. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic), licence: MIT, linked sounds have own terms

- Take it for type driven launch films with a clear cut plan.
- Leave it when the product must be seen working.
- Good to know: Python 3.10+, ffmpeg with libx264.

```text
npx skills add Leonxlnx/cinetic --skill cinetic-studio
```

## Remotion

Your code becomes a finished video. [remotion-dev/remotion](https://github.com/remotion-dev/remotion), licence: Remotion licence, companies may need a paid one

- Take it for films from React, many versions of one film.
- Leave it when one loop. A page and the script in this skill are enough.
- Good to know: Use `useCurrentFrame()` only, never CSS animations.

```text
npx create-video@latest
```
