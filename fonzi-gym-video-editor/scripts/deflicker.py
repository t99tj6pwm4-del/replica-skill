#!/usr/bin/env python3
"""Remove gym-light strobing (every other 60 fps frame brighter / darker / more contrasty) from a raw.
Not a colour grade: each small area of a frame is pulled to the [1 2 1]/4 average of the same area in the frames
before and after, which cancels frame-to-frame alternation and keeps the clip's own look and sharp detail.
  python3 scripts/deflicker.py in.mp4 out.mp4 26.0-47.8 73.8-100.8      # ranges in seconds; the rest passes through
"""
import subprocess, sys
import numpy as np

W, H, FPS, CELL = 720, 1280, 60, 16


def up(n_out, n_in):
    """linear interpolation matrix n_in cells -> n_out pixels, with a light 3-cell smoothing"""
    x = np.clip((np.arange(n_out) + 0.5) * n_in / n_out - 0.5, 0, n_in - 1)
    lo = np.minimum(x.astype(int), n_in - 2); t = x - lo
    m = np.zeros((n_out, n_in)); r = np.arange(n_out)
    m[r, lo] = 1 - t; m[r, lo + 1] += t
    b = np.eye(n_in) * 0.5 + np.eye(n_in, k=1) * 0.25 + np.eye(n_in, k=-1) * 0.25
    return (m @ (b / b.sum(1, keepdims=True))).astype(np.float32)


def main(src, dst, ranges):
    rng = [tuple(float(x) for x in r.split("-")) for r in ranges]
    inside = lambda i: next((k for k, (a, b) in enumerate(rng) if round(a * FPS) <= i < round(b * FPS)), -1)
    rd = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-an", "-vf", f"scale={W}:{H},fps={FPS},format=yuv420p",
                           "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset",
                           "veryfast", "-crf", "12", "-c:a", "copy", dst], stdin=subprocess.PIPE)
    y, c = W * H, W * H // 4
    planes = [(0, y, H, W, CELL), (y, y + c, H // 2, W // 2, CELL // 2), (y + c, y + 2 * c, H // 2, W // 2, CELL // 2)]
    size = y + 2 * c
    ups = {h: up(h, h // n) for _, _, h, _, n in planes} | {w: up(w, w // n) for _, _, _, w, n in planes}

    def small(buf):
        a = np.frombuffer(buf, np.uint8)
        return [a[s:e].reshape(h // n, n, w // n, n).mean((1, 3), dtype=np.float32)
                for s, e, h, w, n in planes]

    def emit(i, p, cur, n):
        k = inside(i)
        a = p[1] if p and inside(i - 1) == k else None
        b = n[1] if n and inside(i + 1) == k else None
        if k < 0 or (a is None and b is None):
            wr.stdin.write(cur[0]); return
        a, b = (b if a is None else a), (a if b is None else b)
        f = np.frombuffer(cur[0], np.uint8).copy()
        for j, (s, e, h, w, _) in enumerate(planes):
            d = ups[h] @ ((a[j] + b[j] - 2 * cur[1][j]) / 4) @ ups[w].T
            f[s:e] = np.clip(f[s:e].reshape(h, w) + d + 0.5, 0, 255).astype(np.uint8).ravel()
        wr.stdin.write(f.tobytes())

    prev = cur = None; i = -1
    while True:
        b = rd.stdout.read(size)
        nxt = (b, small(b) if inside(i + 1) >= 0 else None) if len(b) == size else None
        if cur is not None:
            emit(i, prev, cur, nxt)
        if nxt is None:
            break
        prev, cur, i = cur, nxt, i + 1
    wr.stdin.close()
    if wr.wait() or rd.wait():
        sys.exit("deflicker: ffmpeg failed")
    print(f"deflicker: {i + 1} frames -> {dst}")


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
