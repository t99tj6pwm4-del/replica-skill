#!/usr/bin/env python3
"""Hold the room light steady in a locked-off shot whose exposure pumps (short brighter / darker stretches, 30 fps cut).
Not a colour grade: the still background corners are measured in every frame and short jumps away from their own running
median (1.5 s) are taken out; slow changes and the clip's own look stay. Only the given ranges change, audio is copied.
  python3 scripts/fix_flash.py in.mp4 out.mp4 5.6-25.9 70.3-86.7     # one range per shot, never across a cut
"""
import subprocess, sys
import numpy as np

W, H, FPS, WIN = 1080, 1920, 30, 45
CORNERS = [(0, .16, 0, .33), (0, .16, .67, 1), (.34, .47, 0, .14)]   # y0 y1 x0 x1, places he does not reach


def levels(src):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-an", "-vf", "scale=72:128:flags=area", "-pix_fmt", "yuv420p",
                        "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(r, np.uint8).reshape(-1, 72 * 128 * 3 // 2)[:, :72 * 128].reshape(-1, 128, 72).astype(float)
    return np.stack([y[:, int(a * 128):int(b * 128), int(c * 72):int(d * 72)].mean((1, 2)) for a, b, c, d in CORNERS], 1)


def main(src, dst, ranges):
    L = levels(src); D = np.zeros(len(L))
    for r in ranges:
        a, b = (round(float(x) * FPS) for x in r.split("-")); b = min(b, len(L))
        for i in range(a, b):
            k = L[max(a, i - WIN // 2):min(b, i + WIN // 2 + 1)]
            D[i] = np.median(np.median(k, 0) - L[i])
        print(f"{r}: largest correction {np.abs(D[a:b]).max():.1f} of 255, {int((np.abs(D[a:b]) > 1).sum())} of {b - a} frames over 1")
    rd = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-an", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-g", "30", "-c:a", "copy",
                           "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    v = np.arange(256, dtype=float); size = W * H * 3 // 2
    w = np.clip((v - 16) / 16, 0, 1) * np.clip((235 - v) / 120, 0, 1)   # leave pure black and the lamps alone
    for i in range(len(L)):
        f = rd.stdout.read(size)
        if abs(D[i]) > .25:
            lut = np.clip(v + D[i] * w + .5, 0, 255).astype(np.uint8); f = lut[np.frombuffer(f[:W * H], np.uint8)].tobytes() + f[W * H:]
        wr.stdin.write(f)
    wr.stdin.close(); wr.wait(); print(f"fix_flash: {len(L)} frames -> {dst}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
