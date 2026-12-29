# Timing, weight, springs

Starting values from our own shots. Watch the result and change them, they are not laws.

## How long things take

| Move | Time | Curve |
|---|---|---|
| Button, toggle, small tap | 0.12 to 0.2 s | fast out, soft end |
| Card or word arrives | 0.35 to 0.6 s | strong ease out |
| Something heavy starts | 0.5 to 0.9 s | slow in, it needs time to get going |
| Something heavy stops | 0.3 s plus a small settle | hard end, then 2 to 4 percent back |
| Camera push | the whole shot, 3 to 8 percent | almost linear |
| Rest before the big moment | 8 to 14 frames at 60 fps | nothing moves |
| Rest after it | 0.6 to 1.2 s | only small life: dust, breathing |

A film where every move has the same length and the same curve looks generated. Use at least one very short and one long move.

## A spring you can seek

It depends on `t` only, so any frame can be drawn alone.

```js
// 0 before the start, passes 1, settles on 1. f = swings per second, d = damping 0..1
const spring = (t, f = 2.2, d = .45) => {
  if (t <= 0) return 0
  const w = 6.2832 * f, q = w * Math.sqrt(1 - d * d)
  return 1 - Math.exp(-d * w * t) * (Math.cos(q * t) + d * w / q * Math.sin(q * t))
}
```

Light things: `f` 3 to 4, `d` .4. Heavy things: `f` 1.2 to 1.8, `d` .7.

## Weight

- Heavy parts start late and stop late. Loose parts follow 2 to 5 frames behind the part that pulls them.
- Before a jump the body goes down. Before a throw the arm goes back. Skip it and the move has no force.
- Something lands: the ground answers. Dust, a dent, a neighbour that shakes, a shadow that closes.
- Squash keeps the volume: 20 percent lower means about 25 percent wider.

## Walking and running

- Four key poses: contact, down, passing, up. The hips are lowest at "down".
- Hips lead, the chest answers a frame later, the hands two more.
- The foot on the ground does not slide. Print its world position for one cycle.

## Drawn animation

- Draw the character 12 times a second, move the camera at the full frame rate.
- Hold a strong pose, then change in two or three drawings. Even spacing looks like a puppet.

## Loops

- Use whole numbers of cycles: `Math.sin(t / duration * 2 * Math.PI * n)` with `n` = 1, 2, 3.
- Noise loops when you walk in a circle through it, not in a line.
- The last frame is the one *before* the first one. If both are equal, the loop stutters.

## Three questions for every shot

1. What moves first, and what follows it?
2. Where is the one moment people would replay?
3. What is still alive when everything else rests?
