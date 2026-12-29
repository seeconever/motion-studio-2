#!/usr/bin/env python3
"""Check the movement of a finished clip with numbers.
  python motion.py out/shot.mp4 [--loop]
Finds dead time (nothing moves), sudden jumps, and tells if the loop closes."""
import argparse, shutil, subprocess, sys
try: import numpy as np
except ImportError: sys.exit("Missing: numpy. Run: python -m pip install numpy")
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("video"); ap.add_argument("--loop", action="store_true"); a = ap.parse_args()
if not shutil.which("ffmpeg"): sys.exit("Missing: ffmpeg. Install it from ffmpeg.org")
r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", a.video], capture_output=True, text=True)
if r.returncode or not r.stdout.strip(): sys.exit("Cannot read " + a.video)
n, d = r.stdout.strip().strip(",").split("/"); fps = int(n) / int(d); W, H = 160, 100
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)
if len(F) < 3: sys.exit("Too short to check")
m = np.abs(np.diff(F, axis=0)).mean((1, 2)); med = float(np.median(m)); bad = 0
print(f"{len(F)} frames, {len(F)/fps:.2f} s, {fps:.2f} fps, usual movement {med:.2f}")
run = 0
for i, v in enumerate(list(m) + [99]):
    if v < .04: run += 1
    else:
        if run / fps > .5: bad += 1; print(f"  still for {run/fps:.2f} s from {(i-run)/fps:.2f} s. Is that a hold on purpose?")
        run = 0
for i, v in enumerate(m):
    around = np.median(m[max(0, i - 6):i + 7])
    if v > 6 and v > 5 * max(around, .3): bad += 1; print(f"  jump at {(i+1)/fps:.2f} s ({v:.1f} against {around:.1f}). A cut, or a mistake?")
if a.loop:
    s = float(np.abs(F[-1] - F[0]).mean()); ok = s < max(3 * med, 1.); bad += not ok
    print(f"  loop: last to first {s:.2f}, " + ("closes" if ok else "does not close"))
print("Nothing odd found." if not bad else f"{bad} thing(s) to look at.")
