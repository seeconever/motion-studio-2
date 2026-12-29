# Glass train above the clouds

Repo: [React Three Fiber](https://github.com/pmndrs/react-three-fiber), write a whole 3D scene like a web page. Licence: MIT.
Paste this into Claude Code with the skill installed, or without it.

```text
Build a 12 second loop in React Three Fiber, 1920x1080, 60 fps: a train made of stained glass glides on thin rails above a sea of clouds at dusk.

Sketch: camera at window height, 35 mm, the train enters from the right third and fills half the frame by second 4. One dark mountain on the left gives the scale.
Colour: sky #2A2350 to #D77A6B at the horizon, glass in ruby #B3202E, amber #F0A038 and a little teal. Nothing else is saturated.
Light: the sun is already down. Warm lamps inside the wagons do the work, so each pane glows and throws its colour on the clouds below.
Final: fog in three layers at different speeds, tiny stars, 0.4 px of film grain, a slow push of 6 percent.

Every pane is a real mesh with lead lines between the pieces, not one texture. The first and last frame must match. Check a 100% crop of one window: you should see uneven glass, not flat colour.

Work in four passes: sketch, colour, light, final. After each one render three stills, open them, name the weakest thing and fix it before you go on.
```

Install line of the repo, check its README first:

```text
npm install three @react-three/fiber
```

Tip: Freeze the camera first. A good glass scene with a bad path still looks like a tech demo.
