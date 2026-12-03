"""Gera carrosseis e imagens unicas 1080x1350 na identidade da MA Solucoes Digital.
Uso: python3 artes.py <saida_dir>
"""
import math, os, sys
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
BG1, BG2 = (8, 12, 26), (16, 28, 58)
WHITE, MUTED = (240, 244, 255), (140, 155, 190)
ACCENT, RED, GREEN = (34, 211, 238), (255, 84, 104), (52, 211, 120)
CARD, CARD_EDGE = (20, 30, 56), (44, 60, 100)
HANDLE = "@masolucoesdigital"
MX = 90  # margem lateral


@lru_cache(None)
def font(w, s):
    if w == "mono":
        return ImageFont.truetype(MONO, s)
    return ImageFont.truetype(INTER.format(w), s)


@lru_cache(None)
def background():
    img = Image.new("RGB", (W, H), BG1)
    px = img.load()
    for y in range(H):
        for x in range(W):
            g = max(0.0, 1 - math.hypot(x - W * 0.85, y - H * 0.1) / 1300) * 0.9
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * g) for i in range(3))
    d = ImageDraw.Draw(img)
    for y in range(60, H, 60):
        for x in range(60, W, 60):
            d.point((x, y), fill=(36, 48, 80))
    return img


def wrap(d, s, f, maxw):
    out = []
    for para in s.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def block(d, x, y, s, f, fill, maxw, lh=1.25, center=False):
    for ln in wrap(d, s, f, maxw):
        if center:
            d.text((W / 2 - d.textlength(ln, font=f) / 2, y), ln, font=f, fill=fill)
        else:
            d.text((x, y), ln, font=f, fill=fill)
        y += f.size * lh
    return y


def header(d, idx=None, total=None):
    d.ellipse((MX, 70, MX + 56, 126), fill=ACCENT)
    f = font("Black", 22)
    d.text((MX + 28 - d.textlength("MA", font=f) / 2, 85), "MA", font=f, fill=BG1)
    d.text((MX + 72, 80), HANDLE, font=font("SemiBold", 32), fill=WHITE)
    if idx is not None:
        s = f"{idx}/{total}"
        f2 = font("SemiBold", 28)
        d.text((W - MX - d.textlength(s, font=f2), 84), s, font=f2, fill=MUTED)


def footer(d, text="arraste para o lado  →"):
    f = font("SemiBold", 30)
    d.text((W - MX - d.textlength(text, font=f), H - 110), text, font=f, fill=ACCENT)


def pill(d, x, y, s, bg, fg=BG1, size=30):
    f = font("Black", size)
    w = d.textlength(s, font=f) + 48
    d.rounded_rectangle((x, y, x + w, y + size + 30), (size + 30) / 2, fill=bg)
    d.text((x + 24, y + 13), s, font=f, fill=fg)
    return w


def new():
    img = background().copy()
    return img, ImageDraw.Draw(img)


# ---------- layouts ----------

def s_hook(sl, i, n):
    img, d = new()
    header(d, i, n)
    y = 330
    if sl.get("kicker"):
        pill(d, MX, y, sl["kicker"], ACCENT)
        y += 120
    for txt, col in sl["lines"]:
        y = block(d, MX, y, txt, font("Black", sl.get("size", 104)), col, W - 2 * MX, 1.08)
    if sl.get("sub"):
        block(d, MX, y + 40, sl["sub"], font("SemiBold", 42), MUTED, W - 2 * MX, 1.3)
    footer(d)
    return img


def s_item(sl, i, n):
    img, d = new()
    header(d, i, n)
    col = sl.get("color", ACCENT)
    num = sl.get("num")
    y = 260
    if num:
        f = font("Black", 150)
        d.text((MX, y - 20), num, font=f, fill=col)
        y += 190
    y = block(d, MX, y, sl["title"], font("ExtraBold", 68), WHITE, W - 2 * MX, 1.12)
    d.rounded_rectangle((MX, y + 30, MX + 120, y + 40), 5, fill=col)
    y = block(d, MX, y + 80, sl["body"], font("SemiBold", 42), (205, 214, 240), W - 2 * MX, 1.38)
    if sl.get("tip"):
        f = font("SemiBold", 36)
        lines = wrap(d, sl["tip"], f, W - 2 * MX - 80)
        bh = len(lines) * 48 + 60
        y0 = max(y + 50, 0)
        if y0 + bh > H - 150:
            y0 = H - 150 - bh
        d.rounded_rectangle((MX, y0, W - MX, y0 + bh), 24, fill=CARD, outline=CARD_EDGE, width=3)
        yy = y0 + 30
        for ln in lines:
            d.text((MX + 40, yy), ln, font=f, fill=ACCENT)
            yy += 48
    if i < n:
        footer(d)
    return img


def s_mito(sl, i, n):
    img, d = new()
    header(d, i, n)
    y = 240
    pill(d, MX, y, "MITO", RED, WHITE, 34)
    y = block(d, MX, y + 100, sl["mito"], font("ExtraBold", 60), WHITE, W - 2 * MX, 1.15)
    d.line((MX, y + 45, W - MX, y + 45), fill=CARD_EDGE, width=3)
    y += 100
    pill(d, MX, y, "VERDADE", GREEN, BG1, 34)
    block(d, MX, y + 100, sl["verdade"], font("SemiBold", 42), (205, 214, 240), W - 2 * MX, 1.38)
    if i < n:
        footer(d)
    return img


def s_cta(sl, i, n):
    img, d = new()
    header(d, i, n)
    y = 300
    for txt, col in sl["lines"]:
        y = block(d, MX, y, txt, font("Black", sl.get("size", 88)), col, W - 2 * MX, 1.1)
    y = block(d, MX, y + 50, sl["body"], font("SemiBold", 42), (205, 214, 240), W - 2 * MX, 1.38)
    y += 60
    for b, col in sl["buttons"]:
        f = font("Bold", 40)
        d.rounded_rectangle((MX, y, W - MX, y + 100), 50, fill=col)
        d.text((W / 2 - d.textlength(b, font=f) / 2, y + 27), b, font=f, fill=BG1)
        y += 130
    f = font("Medium", 34)
    s = "Sites • Sistemas • Apps • Automações"
    d.text((W / 2 - d.textlength(s, font=f) / 2, H - 120), s, font=f, fill=MUTED)
    return img


def s_steps(sl, i, n):
    """imagem unica com etapas numeradas"""
    img, d = new()
    header(d)
    y = 190
    y = block(d, MX, y, sl["title"], font("Black", 70), WHITE, W - 2 * MX, 1.08)
    if sl.get("sub"):
        y = block(d, MX, y + 15, sl["sub"], font("SemiBold", 36), MUTED, W - 2 * MX, 1.3)
    y += 40
    steps = sl["steps"]
    gap = 22
    avail = H - 150 - y
    bh = (avail - gap * (len(steps) - 1)) / len(steps)
    for k, (t, b) in enumerate(steps):
        d.rounded_rectangle((MX, y, W - MX, y + bh), 26, fill=CARD, outline=CARD_EDGE, width=3)
        cx, cy = MX + 70, y + bh / 2
        d.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), fill=ACCENT)
        f = font("Black", 40)
        s = str(k + 1)
        d.text((cx - d.textlength(s, font=f) / 2, cy - 25), s, font=f, fill=BG1)
        tx = MX + 150
        d.text((tx, y + bh / 2 - 52), t, font=font("ExtraBold", 42), fill=WHITE)
        d.text((tx, y + bh / 2 + 6), b, font=font("SemiBold", 31), fill=(190, 200, 230))
        y += bh + gap
    f = font("SemiBold", 30)
    s = sl.get("foot", "")
    d.text((W / 2 - d.textlength(s, font=f) / 2, H - 105), s, font=f, fill=ACCENT)
    return img


def s_poll(sl, i, n):
    img, d = new()
    header(d)
    y = 210
    pill(d, MX, y, sl["kicker"], ACCENT)
    y = block(d, MX, y + 110, sl["title"], font("Black", 74), WHITE, W - 2 * MX, 1.08)
    y += 50
    for letter, txt in sl["options"]:
        d.rounded_rectangle((MX, y, W - MX, y + 120), 30, fill=CARD, outline=CARD_EDGE, width=3)
        d.rounded_rectangle((MX + 20, y + 20, MX + 100, y + 100), 20, fill=ACCENT)
        f = font("Black", 46)
        d.text((MX + 60 - d.textlength(letter, font=f) / 2, y + 30), letter, font=f, fill=BG1)
        d.text((MX + 130, y + 36), txt, font=font("Bold", 42), fill=WHITE)
        y += 145
    block(d, MX, y + 20, sl["foot"], font("SemiBold", 38), ACCENT, W - 2 * MX, 1.3, center=True)
    return img


LAYOUTS = dict(hook=s_hook, item=s_item, mito=s_mito, cta=s_cta, steps=s_steps, poll=s_poll)


def render(name, slides, out):
    os.makedirs(out, exist_ok=True)
    files = []
    n = len(slides)
    for i, sl in enumerate(slides, 1):
        img = LAYOUTS[sl["t"]](sl, i, n)
        fn = f"{out}/{name}.png" if n == 1 else f"{out}/{name}-{i:02d}.png"
        img.save(fn, optimize=True)
        files.append(fn)
    return files
