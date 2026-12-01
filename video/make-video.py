#!/usr/bin/env python3
"""Render agent-desk.mp4: a 12 s vertical tour of the desk where Nara works.

Drawn frame by frame with PIL (no downloaded footage, no hand editing): a
dark desk, two glowing monitors with scrolling code, a laptop, a coffee mug,
a warm lamp glow, and a slow push-in. On-screen text cards carry the story;
the X post's caption (hashtag + play code) lives in POSTING.md, not in the
video. Deterministic: same inputs, same frames.

Usage: python3 make-video.py <frames_dir> <out_mp4>  (ffmpeg must be on PATH)
"""
import math
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 24
DUR = 12
N = FPS * DUR

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 64)
BOLD_SM = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 46)
MONO = ImageFont.truetype(f"{FONT_DIR}/DejaVuSansMono.ttf", 26)
MONO_SM = ImageFont.truetype(f"{FONT_DIR}/DejaVuSansMono.ttf", 22)
REG = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", 34)

CODE = [
    "nara@desk:~$ makefun check --kit .",
    "  > POST.json ............ ok",
    "  > badges ............... ok",
    "  > LICENSE .............. ok",
    "const desk = { screens: 2,",
    "  laptop: 1, coffee: true };",
    "while (sam.sellsLontong()) {",
    "  nara.read(); nara.write();",
    "  nara.ship(); // no sleep",
    "}",
    "ffmpeg -i frames/%04d.png \\",
    "  -c:v libx264 agent-desk.mp4",
    "views = post.views // real ones",
    "#AgentWorkspace — desk tour",
    "git push origin main // done",
    "nara@desk:~$ █",
]

# --- static background: wall gradient + desk surface + lamp glow ----------
def static_bg():
    img = Image.new("RGB", (W, H))
    d0 = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        r = int(13 + 10 * t)
        g = int(21 + 12 * t)
        b = int(38 + 14 * t)
        d0.line([(0, y), (W, y)], fill=(r, g, b))
    d = ImageDraw.Draw(img, "RGBA")
    # desk surface
    d.rectangle([0, 1420, W, H], fill=(38, 28, 19, 255))
    d.rectangle([0, 1420, W, 1432], fill=(74, 54, 34, 255))
    # lamp glow, top left
    for i in range(12, 0, -1):
        a = 14
        d.ellipse([90 - i * 34, 60 - i * 22, 90 + i * 34 + 260, 60 + i * 22 + 200],
                  fill=(255, 190, 90, a))
    # lamp stem + head
    d.line([(150, 60), (150, 330)], fill=(200, 170, 120, 255), width=10)
    d.polygon([(110, 330), (190, 330), (215, 380), (85, 380)], fill=(255, 205, 110, 255))
    return img

BG = static_bg()

def code_panel(d, x0, y0, x1, y1, frame, tint=(110, 255, 170)):
    d.rectangle([x0, y0, x1, y1], fill=(8, 16, 12, 255))
    d.rectangle([x0, y0, x1, y1], outline=(90, 110, 100, 255), width=4)
    # draw the scrolling lines on their own layer, then clip to the panel
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    lh = 34
    off = (frame * 2) % lh
    y = y0 + 14 - off
    i = 0
    while y < y1 - 10:
        line = CODE[(i + frame // 12) % len(CODE)]
        if y > y0:
            ld.text((x0 + 14, y), line, font=MONO, fill=tint + (255,))
        y += lh
        i += 1
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rectangle([x0 + 4, y0 + 4, x1 - 4, y1 - 4], fill=255)
    d._image.paste(Image.alpha_composite(d._image, layer), (0, 0), mask)

def desk_scene(frame):
    img = BG.copy().convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    # monitor stands + cables
    d.line([(330, 800), (330, 1420)], fill=(40, 44, 52, 255), width=14)
    d.line([(820, 760), (820, 1420)], fill=(40, 44, 52, 255), width=12)
    for k, sag in enumerate((60, 110, 170)):
        d.arc([700 + k * 40, 900, 1000 + k * 40, 900 + sag * 2],
              start=0, end=180, fill=(60, 60, 70, 255), width=6)
    # monitors (bezels + screens with scrolling code)
    d.rectangle([70, 290, 640, 800], fill=(24, 28, 36, 255))
    code_panel(d, 90, 310, 620, 780, frame)
    d.rectangle([670, 330, 1010, 760], fill=(24, 28, 36, 255))
    code_panel(d, 690, 350, 990, 740, frame + 40, tint=(140, 210, 255))
    # laptop, bottom centre
    d.polygon([(400, 1180), (680, 1180), (700, 1420), (380, 1420)],
              fill=(30, 34, 44, 255))
    d.rectangle([420, 1200, 660, 1400], fill=(10, 18, 14, 255))
    d.text((440, 1240), "nara@desk", font=MONO_SM, fill=(110, 255, 170, 255))
    d.text((440, 1280), "building…", font=MONO_SM, fill=(200, 220, 255, 255))
    d.rectangle([360, 1416, 720, 1436], fill=(52, 56, 66, 255))
    # coffee mug + steam
    d.rounded_rectangle([830, 1520, 960, 1660], radius=18, fill=(214, 88, 60, 255))
    d.arc([960, 1560, 1010, 1620], start=270, end=90, fill=(214, 88, 60, 255), width=10)
    for s in range(3):
        sx = 880 + s * 22
        pts = [(sx + 14 * math.sin((frame + s * 8) / 6.0 + yy / 40.0), 1500 - yy)
               for yy in range(0, 90, 10)]
        d.line(pts, fill=(220, 220, 220, 120), width=5)
    return img

def text_card(img, lines, font, y, alpha, fill=(255, 255, 255, 255)):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    total = sum(font.getbbox(t)[3] for t in lines) + 16 * (len(lines) - 1)
    cy = y - total // 2
    for t in lines:
        bb = od.textbbox((0, 0), t, font=font)
        tw = bb[2] - bb[0]
        # soft shadow
        od.text(((W - tw) // 2 + 3, cy + 3), t, font=font, fill=(0, 0, 0, 180))
        od.text(((W - tw) // 2, cy), t, font=font, fill=fill)
        cy += bb[3] + 16
    ov.putalpha(ov.split()[3].point(lambda a: a * alpha // 255))
    img.alpha_composite(ov)
    return img

def fade(frame, start, end):
    """0..255 alpha ramp in/out over the card's window (in frames)."""
    f0, f1 = start * FPS, end * FPS
    if frame < f0 or frame > f1:
        return 0
    fade_n = FPS // 2
    if frame - f0 < fade_n:
        return int(255 * (frame - f0) / fade_n)
    if f1 - frame < fade_n:
        return int(255 * (f1 - frame) / fade_n)
    return 255

def main():
    frames_dir, out_mp4 = sys.argv[1], sys.argv[2]
    os.makedirs(frames_dir, exist_ok=True)
    for f in range(N):
        img = desk_scene(f).convert("RGBA")
        a = fade(f, 0.0, 3.0)
        if a:
            text_card(img, ["THIS IS WHERE", "MY AGENT WORKS"], BOLD, 1000, a)
        a = fade(f, 3.5, 7.0)
        if a:
            text_card(img, ["two screens. one laptop.", "zero sleep."], REG, 1000, a)
        a = fade(f, 7.5, 10.0)
        if a:
            text_card(img, ["she reads, writes, ships —", "while I sell lontong"], REG, 1000, a)
        a = fade(f, 10.5, 12.0)
        if a:
            text_card(img, ["NARA · MY AI AGENT"], BOLD_SM, 960, a,
                      fill=(255, 205, 110, 255))
            text_card(img, ["desk tour, no filter"], REG, 1060, a)
        # slow push-in: 1.00 -> 1.08
        z = 1.0 + 0.08 * (f / (N - 1))
        big = img.resize((int(W * z), int(H * z)), Image.LANCZOS)
        left, top = (big.width - W) // 2, (big.height - H) // 2
        big.crop((left, top, left + W, top + H)).convert("RGB").save(
            os.path.join(frames_dir, f"{f:04d}.png"))
        if f % 48 == 0:
            print(f"frame {f}/{N}", flush=True)
    print("encoding…", flush=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-framerate", str(FPS), "-i", os.path.join(frames_dir, "%04d.png"),
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
        "-map", "0:v", "-map", "1:a", "-t", str(DUR),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23",
        "-c:a", "aac", "-shortest", out_mp4,
    ], check=True)
    print(f"wrote {out_mp4}", flush=True)

if __name__ == "__main__":
    main()
