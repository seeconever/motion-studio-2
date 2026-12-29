<p align="center"><a href="https://www.senyo-labs.xyz/motion-studio_v2"><img src="assets/banner.webp" width="100%" alt="Motion Studio 2. 20 viral clips, 20 free repos, one skill for Claude Code."></a></p>

<p align="center">Most AI shots die because Claude renders first and looks later.<br>This skill makes it draw first: <b>sketch, colour, light, final</b>. It opens its own frames after every pass<br>and moves on only when the last one holds up.</p>

<p align="center"><a href="https://www.senyo-labs.xyz/motion-studio_v2"><img src="assets/btn-page.png" height="48" alt="Open the studio"></a></p>

<p align="center"><img src="assets/build.webp" width="100%" alt="A lighthouse at dusk goes from pencil sketch to flat colour, grey light and the final picture, then the loop plays."></p>

<p align="center"><sub>This is <a href="skills/motion-studio-2/assets/stage.html">the starter scene</a> inside the skill. One HTML file, no libraries. Open it and press 1, 2, 3, 4.</sub></p>

<h3><img src="assets/head-start.webp" width="100%" alt="Start in one minute"></h3>

**Mac and Linux**

```bash
git clone https://github.com/seeconever/motion-studio-2.git
mkdir -p ~/.claude/skills
cp -r motion-studio-2/skills/motion-studio-2 ~/.claude/skills/
```

**Windows PowerShell**

```powershell
git clone https://github.com/seeconever/motion-studio-2.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force motion-studio-2\skills\motion-studio-2 "$HOME\.claude\skills\"
```

Open Claude Code in an empty folder and say what you want to see:

```text
/motion-studio-2 a night train crosses a paper city, 8 second loop, 1280x800
```

You need Python with Playwright and Pillow, Chrome, and ffmpeg for the video. The skill says what is missing and asks before it installs anything.

<h3><img src="assets/head-passes.webp" width="100%" alt="Four passes, four questions"></h3>

<p align="center"><img src="assets/passes.webp" width="100%" alt="The same lighthouse four times: pencil lines, flat colour, grey light, final."></p>

| Pass | Claude has to answer |
|---|---|
| **Sketch** | Is it clear what this is and where to look? |
| **Colour** | Does the eye land on the right thing? |
| **Light** | Do I believe the space? |
| **Final** | Does it hold up at 100%? |

If the answer is no, it goes back one pass. It is not allowed to hide a weak sketch under bloom and grain.

| Inside | What it is |
|---|---|
| [`SKILL.md`](skills/motion-studio-2/SKILL.md) | the whole workflow |
| [`references/`](skills/motion-studio-2/references) | when to take which repo, timing in numbers, checks for faces, water, type, products |
| [`assets/stage.html`](skills/motion-studio-2/assets/stage.html) | the lighthouse: one scene, four ways to draw it |
| [`scripts/passes.py`](skills/motion-studio-2/scripts/passes.py) | stills of every pass on one sheet, or the finished MP4 |
| [`scripts/motion.py`](skills/motion-studio-2/scripts/motion.py) | finds dead time, sudden jumps and loops that do not close |
| [`examples/`](examples) | 3 prompts ready to paste: [Glass train above the clouds](examples/01-glass-train-above-the-clouds.md), [Angry little sun](examples/02-angry-little-sun.md), [3D katana](examples/03-3d-katana.md) |

The other 17 prompts are on [the page](https://www.senyo-labs.xyz/motion-studio_v2). Free, it opens with the link of our post and a follow.

<h3><img src="assets/head-repos.webp" width="100%" alt="The 20 repos"></h3>

| Repo | What it does | From → to | Stars |
|---|---|---|---|
| [React Three Fiber](https://github.com/pmndrs/react-three-fiber) | Write a whole 3D scene like a web page | Empty sky → **Glass train above the clouds** | 34.8k |
| [EZ-Tree](https://github.com/dgreenheck/ez-tree) | Real trees from a few sliders | Flat lawn → **Moonlit orchard** | 1.9k |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Stops Claude from making template slop | Template hero → **Lipstick ad** | 135k |
| [p5.js](https://github.com/processing/p5.js) | Patterns that move, drawn in code | Plain gradient → **Living pixels** | 24.6k |
| [Shader Skills](https://github.com/gokayfem/shader-skills) | Skin, water and light shaders for your agent | Grey head → **Skin that flinches** | 1.6k |
| [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app) | Drop in a model, it gets bones and a walk | Stiff pose → **Real run** | 4k |
| [Claude Animation Skills](https://github.com/artemnovitckii/claude-animation-skills) | 16 animation styles Claude can copy | Flat icon → **Angry little sun** | 4.4k |
| [OpenToonz](https://github.com/opentoonz/opentoonz) | Free studio for real 2D cartoons | Stiff puppet → **Cartoon hero** | 8.7k |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills) | Teaches Claude how Blender pros work | Empty scene → **Ant's eye view** | 8.1k |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | One picture in, a 3D object out | One picture → **3D katana** | 14.1k |
| [OneTake](https://github.com/feitangyuan/onetake) | One camera move, zero cuts | Ten cuts → **One flight** | 5.4k |
| [Papercraft](https://github.com/xikhar/papercraft) | Pop-up paper worlds from one prompt | Flat map → **Pop-up garden** | 5.4k |
| [Kokoro](https://github.com/hexgrad/kokoro) | Free voice that runs on your laptop | Silent slides → **Live news show** | 11.2k |
| [Cinecode](https://github.com/sarpstar/cinecode) | Short films made only from code | One idea → **Two-minute film** | 3.7k |
| [Manim](https://github.com/3b1b/manim) | Numbers that move like 3Blue1Brown | Boring chart → **Story of numbers** | 98.3k |
| [Explainer Video](https://github.com/doorlessai/explainer-video) | 100+ viral YouTube styles, ready to copy | Textbook page → **Inside your skin** | 7.5k |
| [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 124 product shots Claude can build | Product photo → **Full product ad** | 29.7k |
| [Motion](https://github.com/motiondivision/motion) | Buttons and cards that feel alive | Dead button → **UI you want to touch** | 37.6k |
| [Cinetic](https://github.com/Leonxlnx/cinetic) | Launch films directed by your agent | Plain slogan → **Launch film** | 15.3k |
| [Remotion](https://github.com/remotion-dev/remotion) | Your code becomes a finished video | Static logo → **Logo in motion** | 82.2k |

Stars from 29 December 2026. When to take each one and when to leave it: [repos.md](skills/motion-studio-2/references/repos.md).

<h3><img src="assets/head-credits.webp" width="100%" alt="Credits and licences"></h3>

On the page every repo sits next to a clip that blew up on X: 20 clips, 18 people, 4.9M views. The clips belong to them and are **not in this repo**.
A repo next to a clip helps you get that kind of look. It does not mean the author used it. All names and posts: [CREDITS.md](CREDITS.md).

Watch three licences before paid work: **OneTake** is noncommercial, **Remotion** asks bigger companies for a licence, **p5.js** is LGPL-2.1.

Our own text, scripts and the lighthouse are [MIT](LICENSE). This is an independent project, not made or approved by Anthropic.

Before this one: [Motion Studio](https://github.com/seeconever/motion-studio), [Anime Studio](https://github.com/seeconever/anime-studio), [Game Studio](https://github.com/seeconever/game-studio).
