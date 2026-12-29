# 3D katana

Repo: [TRELLIS.2](https://github.com/microsoft/TRELLIS.2), one picture in, a 3D object out. Licence: MIT, some dependencies have own terms.
Paste this into Claude Code with the skill installed, or without it.

```text
Start from one drawing of a ceremonial sword, sword.png. Turn it into a 3D model with TRELLIS.2, clean it in Blender and show it in a three.js viewer.

Sketch: split the model into blade, guard, grip and tassel. Put the real length, 98 cm, into the scene. Fix holes and mirrored faces before any material.
Colour: violet steel, gold guard, dark plum wrap, pale pink blossom. Black background #0E0B0C.
Light: one soft strip from the left that runs along the blade when it turns, one small warm light behind the guard.
Final: a slow orbit of 14 seconds, petals drift past the lens, the tassel swings late. Drag turns the sword, release lets it settle.

Compare the model with the drawing from the same angle, side by side, and list three differences. Fix the biggest one. GLB under 12 MB, 60 fps on a laptop.

Work in four passes: sketch, colour, light, final. After each one render three stills, open them, name the weakest thing and fix it before you go on.
```

Install line of the repo, check its README first:

```text
git clone -b main https://github.com/microsoft/TRELLIS.2.git --recursive
```

Tip: TRELLIS.2 wants Linux and a big NVIDIA card. No card: use a hosted demo and bring the GLB here.
