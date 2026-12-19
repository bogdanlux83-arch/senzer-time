"""Generate Senzer Time PNG icons (purple gradient + white clock) with no dependencies."""

import math
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ASSETS = ROOT / "assets"

TOP = (192, 132, 252)
MID = (126, 34, 206)
BOTTOM = (46, 6, 82)


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def background(x, y):
    t = (x + y) / 2
    if t < 0.5:
        return lerp(TOP, MID, t / 0.5)
    return lerp(MID, BOTTOM, (t - 0.5) / 0.5)


def seg_dist(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    cx, cy = ax + t * dx, ay + t * dy
    return math.hypot(px - cx, py - cy)


CX, CY = 0.5, 0.5
RING_R, RING_W = 0.30, 0.034
HOUR = (CX + 0.15 * math.cos(math.radians(-150)), CY + 0.15 * math.sin(math.radians(-150)))
MINUTE = (CX + 0.205 * math.cos(math.radians(-30)), CY + 0.205 * math.sin(math.radians(-30)))
TICKS = [
    (CX + 0.245 * math.cos(math.radians(a)), CY + 0.245 * math.sin(math.radians(a)))
    for a in range(0, 360, 30)
]


def is_white(x, y):
    d = math.hypot(x - CX, y - CY)
    if abs(d - RING_R) < RING_W / 2:
        return True
    if d < 0.03:
        return True
    if seg_dist(x, y, CX, CY, *HOUR) < 0.022:
        return True
    if seg_dist(x, y, CX, CY, *MINUTE) < 0.017:
        return True
    return any(math.hypot(x - tx, y - ty) < 0.011 for tx, ty in TICKS)


def render(size):
    rows = []
    offsets = (0.25, 0.75)
    for py in range(size):
        row = bytearray([0])
        for px in range(size):
            r = g = b = 0.0
            for oy in offsets:
                for ox in offsets:
                    x = (px + ox) / size
                    y = (py + oy) / size
                    c = (255, 255, 255) if is_white(x, y) else background(x, y)
                    r += c[0]
                    g += c[1]
                    b += c[2]
            row += bytes((int(r / 4), int(g / 4), int(b / 4)))
        rows.append(bytes(row))
    return b"".join(rows)


def write_png(path, size):
    raw = render(size)

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)
    print(f"wrote {path.relative_to(ROOT)} ({size}px)")


if __name__ == "__main__":
    write_png(DOCS / "icon-512.png", 512)
    write_png(DOCS / "icon-192.png", 192)
    write_png(DOCS / "apple-touch-icon.png", 180)
    write_png(DOCS / "favicon.png", 64)
    write_png(ASSETS / "senzer_time_logo.png", 512)
    write_png(ASSETS / "favicon.png", 64)
