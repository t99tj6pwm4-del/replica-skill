#!/usr/bin/env python3
"""Even out single frames that flash darker / brighter than both neighbours (30 fps cut version). Not a colour grade:
only flagged frames change, each area is pulled to the average brightness of the same area one frame before and after.
  python3 scripts/fix_flash.py in.mp4 out.mp4 5.6-25.9 70.3-86.7     # ranges in seconds; audio is copied
"""
import subprocess, sys
import numpy as np

W, H, FPS, GX, GY = 1080, 1920, 30, 9, 16
LIMIT = 1.8   # % brightness off the neighbours' average


def up(n, g):
    x = np.clip((np.arange(n) + .5) * g / n - .5, 0, g - 1); lo = np.minimum(x.astype(int), g - 2); t = x - lo
    m = np.zeros((n, g), np.float32); r = np.arange(n); m[r, lo] = 1 - t; m[r, lo + 1] += t
    return m


def main(src, dst, ranges):
    rng = [tuple(round(float(x) * FPS) for x in r.split("-")) for r in ranges]
    rd = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-an", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-c:a", "copy",
                           "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    size = W * H * 3 // 2; uy, ux = up(H, GY), up(W, GX)
    read = lambda: (lambda b: np.frombuffer(b, np.uint8) if len(b) == size else None)(rd.stdout.read(size))
    grid = lambda f: f[:W * H].reshape(H, W).reshape(GY, H // GY, GX, W // GX).mean((1, 3)) if f is not None else None
    prev, cur, gp, gc, i, n = None, read(), None, None, 0, 0
    gc = grid(cur)
    while cur is not None:
        nxt = read(); gn = grid(nxt); out = cur.tobytes()
        if gp is not None and gn is not None and any(a < i < b - 1 for a, b in rng):
            t = (gp + gn) / 2; off = (gc.mean() - t.mean()) / t.mean() * 100
            # a flash returns to the old level: the neighbours agree with each other better than with this frame
            if abs(off) > LIMIT and abs(gp.mean() - gn.mean()) < abs(gc.mean() - t.mean()):
                gain = uy @ np.clip((t + 2) / (gc + 2), .8, 1.25).astype(np.float32) @ ux.T
                y = np.clip(cur[:W * H].reshape(H, W) * gain + .5, 0, 255).astype(np.uint8)
                out = y.tobytes() + cur[W * H:].tobytes(); n += 1; print(f"{i / FPS:.2f}s {off:+.1f}%")
        wr.stdin.write(out); prev, cur, gp, gc = cur, nxt, gc, gn; i += 1
    wr.stdin.close(); wr.wait(); print(f"fix_flash: {n} of {i} frames evened -> {dst}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
