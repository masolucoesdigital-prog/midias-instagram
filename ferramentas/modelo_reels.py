import math, os, subprocess, sys
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
OUT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "render" else "out"
os.makedirs(OUT, exist_ok=True)

INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

BG1 = (8, 12, 26)
BG2 = (16, 28, 58)
WHITE = (240, 244, 255)
MUTED = (140, 155, 190)
ACCENT = (34, 211, 238)   # ciano
RED = (255, 84, 104)
GREEN = (52, 211, 120)
CARD = (20, 30, 56)
CARD_EDGE = (44, 60, 100)
HANDLE = "@masolucoesdigital"


@lru_cache(None)
def font(weight, size):
    if weight == "mono":
        return ImageFont.truetype(MONO, size)
    return ImageFont.truetype(INTER.format(weight), size)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, start, dur):
    return clamp((t - start) / dur)


def ease_out(p):
    return 1 - (1 - p) ** 3


def ease_back(p):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2


def make_bg():
    img = Image.new("RGB", (W, H), BG1)
    px = img.load()
    for y in range(H):
        k = y / H
        for x in range(0, W):
            d = math.hypot(x - W * 0.8, y - H * 0.15) / 1500
            g = clamp(1 - d) * 0.9
            r = int(BG1[0] + (BG2[0] - BG1[0]) * g)
            gg = int(BG1[1] + (BG2[1] - BG1[1]) * g)
            b = int(BG1[2] + (BG2[2] - BG1[2]) * g)
            px[x, y] = (r, gg, b)
    d = ImageDraw.Draw(img)
    for y in range(60, H, 60):
        for x in range(60, W, 60):
            d.point((x, y), fill=(36, 48, 80))
    return img.convert("RGBA")


BG = make_bg()


class Frame:
    def __init__(self):
        self.img = BG.copy()

    def layer(self, alpha, fn):
        alpha = clamp(alpha)
        if alpha <= 0.01:
            return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fn(ImageDraw.Draw(lay), lay)
        if alpha < 0.999:
            a = lay.getchannel("A").point(lambda v: int(v * alpha))
            lay.putalpha(a)
        self.img.alpha_composite(lay)


def text_center(d, cx, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)
    return w


def wrap(s, f, maxw, d):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def caption(fr, t, start, s, y, color=WHITE, size=46, weight="SemiBold"):
    p = ease_out(prog(t, start, 0.45))
    f = font(weight, size)

    def draw(d, _):
        lines = wrap(s, f, W - 180, d)
        yy = y + (1 - p) * 40
        for ln in lines:
            text_center(d, W / 2, yy, ln, f, color)
            yy += size * 1.3
    fr.layer(p, draw)


def chrome(fr, scene_idx, n_scenes, t, dur):
    # barras de progresso estilo stories + handle
    def draw(d, _):
        gap, x0, x1, y = 10, 70, W - 70, 70
        seg = (x1 - x0 - gap * (n_scenes - 1)) / n_scenes
        for i in range(n_scenes):
            sx = x0 + i * (seg + gap)
            d.rounded_rectangle((sx, y, sx + seg, y + 6), 3, fill=(50, 64, 100))
            fillp = 1 if i < scene_idx else (t / dur if i == scene_idx else 0)
            if fillp > 0:
                d.rounded_rectangle((sx, y, sx + seg * clamp(fillp), y + 6), 3, fill=ACCENT)
        f = font("SemiBold", 34)
        d.ellipse((70, 112, 118, 160), fill=ACCENT)
        text_center(d, 94, 117, "MA", font("Black", 20), BG1)
        d.text((134, 116), HANDLE, font=f, fill=WHITE)
    fr.layer(1, draw)


def number_badge(fr, t, start, num, title, color=ACCENT):
    p = prog(t, start, 0.5)
    s = ease_back(p) if p > 0 else 0

    def draw(d, _):
        r = 80 * s
        cx, cy = W / 2, 400
        if r > 1:
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=6)
            f = font("Black", max(8, int(70 * s)))
            w = d.textlength(num, font=f)
            d.text((cx - w / 2, cy - 44 * s), num, font=f, fill=color)
    fr.layer(clamp(p * 2), draw)

    p2 = ease_out(prog(t, start + 0.25, 0.5))
    f = font("ExtraBold", 74)

    def draw2(d, _):
        lines = wrap(title, f, W - 160, d)
        y = 530 + (1 - p2) * 50
        for ln in lines:
            text_center(d, W / 2, y, ln, f, WHITE)
            y += 88
    fr.layer(p2, draw2)


# ---------------- CENAS ----------------

def scene_hook(t, dur):
    fr = Frame()
    items = [
        (0.10, "3 SINAIS DE QUE", font("Bold", 52), ACCENT, 620),
        (0.35, "SEU SITE ESTÁ", font("Black", 100), WHITE, 720),
        (0.65, "PERDENDO", font("Black", 150), RED, 850),
        (0.95, "CLIENTES", font("Black", 150), WHITE, 1030),
    ]
    for st, s, f, c, y in items:
        p = prog(t, st, 0.45)
        e = ease_back(p) if s in ("PERDENDO",) else ease_out(p)

        def draw(d, _, s=s, f=f, c=c, y=y, e=e):
            if s == "PERDENDO":
                size = max(10, int(150 * (0.6 + 0.4 * e)))
                ff = font("Black", size)
                text_center(d, W / 2, y + (150 - size) / 2, s, ff, c)
                # sublinhado
                w = d.textlength(s, font=font("Black", 150)) * clamp(prog(t, 1.2, 0.5))
                d.rounded_rectangle((W / 2 - w / 2, y + 175, W / 2 + w / 2, y + 187), 6, fill=RED)
            else:
                text_center(d, W / 2, y + (1 - e) * 60, s, f, c)
        fr.layer(clamp(p * 1.5), draw)

    # seta pulsando
    p = prog(t, 1.9, 0.5)
    bob = math.sin(t * 6) * 12

    def arrow(d, _):
        text_center(d, W / 2, 1330, "veja se o seu tem algum", font("Medium", 44), MUTED)
        cx, y = W / 2, 1420 + bob
        d.line((cx, y, cx, y + 70), fill=ACCENT, width=8)
        d.polygon([(cx - 30, y + 50), (cx + 30, y + 50), (cx, y + 90)], fill=ACCENT)
    fr.layer(ease_out(p), arrow)
    return fr


def scene_lento(t, dur):
    fr = Frame()
    number_badge(fr, t, 0.05, "01", "Demora para carregar")
    p = ease_out(prog(t, 0.6, 0.5))

    def card(d, _):
        x0, y0, x1, y1 = 120, 800 + (1 - p) * 60, W - 120, 1260 + (1 - p) * 60
        d.rounded_rectangle((x0, y0, x1, y1), 28, fill=CARD, outline=CARD_EDGE, width=3)
        # barra do navegador
        d.rounded_rectangle((x0, y0, x1, y0 + 80), 28, fill=(28, 40, 72))
        d.rectangle((x0, y0 + 50, x1, y0 + 80), fill=(28, 40, 72))
        for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
            d.ellipse((x0 + 30 + i * 40, y0 + 26, x0 + 56 + i * 40, y0 + 52), fill=c)
        d.rounded_rectangle((x0 + 170, y0 + 20, x1 - 30, y0 + 60), 20, fill=(14, 22, 44))
        d.text((x0 + 195, y0 + 26), "seusite.com.br", font=font("Medium", 26), fill=MUTED)
        # spinner
        cx, cy, r = W / 2, y0 + 220, 60
        ang = (t * 360 * 1.2) % 360
        d.arc((cx - r, cy - r, cx + r, cy + r), 0, 360, fill=(44, 60, 100), width=12)
        d.arc((cx - r, cy - r, cx + r, cy + r), ang, ang + 100, fill=ACCENT, width=12)
        # barra de progresso lenta
        lp = clamp((t - 0.9) / 7.0) ** 0.6 * 0.72
        bx0, bx1, by = x0 + 60, x1 - 60, y0 + 330
        d.rounded_rectangle((bx0, by, bx1, by + 22), 11, fill=(44, 60, 100))
        if lp > 0:
            d.rounded_rectangle((bx0, by, bx0 + (bx1 - bx0) * lp, by + 22), 11, fill=ACCENT)
        d.text((bx0, by + 40), "Carregando...", font=font("Medium", 30), fill=MUTED)
    fr.layer(p, card)

    # cronometro
    secs = max(0.0, (t - 0.9) * 1.25)
    col = WHITE if secs < 3 else RED
    p3 = ease_out(prog(t, 0.9, 0.3))

    def timer(d, _):
        s = f"{secs:0.1f}s"
        text_center(d, W / 2, 1310, s, font("Black", 130), col)
    fr.layer(p3, timer)

    caption(fr, t, 3.4, "Cada segundo de espera é um cliente fechando a aba.", 1500, WHITE, 50)
    return fr


def scene_celular(t, dur):
    fr = Frame()
    number_badge(fr, t, 0.05, "02", "Quebra no celular")
    p = ease_out(prog(t, 0.6, 0.5))
    fix = ease_out(prog(t, 3.0, 0.8))  # 0 = quebrado, 1 = arrumado

    def phone(d, lay):
        pw, ph = 400, 760
        x0 = W / 2 - pw / 2
        y0 = 720 + (1 - p) * 60
        d.rounded_rectangle((x0 - 18, y0 - 18, x0 + pw + 18, y0 + ph + 18), 62, fill=(30, 42, 74))
        d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), 46, fill=(240, 244, 252))
        d.rounded_rectangle((W / 2 - 60, y0 + 14, W / 2 + 60, y0 + 40), 13, fill=(30, 42, 74))
        # conteudo: interpolar posicoes quebradas -> arrumadas
        def lerp(a, b):
            return a + (b - a) * fix
        ix = x0 + 30
        iw = pw - 60
        # header
        d.rectangle((x0 + 8, lerp(y0 + 70, y0 + 60), lerp(x0 + pw + 140, x0 + pw - 8), lerp(y0 + 160, y0 + 130)),
                    fill=(16, 28, 58))
        # titulo
        tf = font("Bold", int(lerp(46, 34)))
        d.text((lerp(ix + 60, ix), lerp(y0 + 190, y0 + 160)),
               "Bem-vindo ao nosso site" if fix < 0.5 else "Bem-vindo!", font=tf, fill=(16, 28, 58))
        # imagem
        d.rounded_rectangle((lerp(ix - 50, ix), lerp(y0 + 270, y0 + 230),
                             lerp(ix + iw + 150, ix + iw), lerp(y0 + 470, y0 + 420)), 16, fill=(170, 190, 230))
        # linhas de texto
        for i in range(3):
            yy = lerp(y0 + 500 + i * 34, y0 + 450 + i * 30)
            d.rounded_rectangle((ix, yy, lerp(ix + iw + 90 - i * 20, ix + iw - i * 40), yy + 14), 7,
                                fill=(190, 200, 220))
        # botao
        bx = lerp(ix + 200, ix)
        by = lerp(y0 + 690, y0 + 570)
        bw = lerp(300, iw)
        d.rounded_rectangle((bx, by, bx + bw, by + 80), 40, fill=GREEN if fix > 0.5 else (200, 200, 210))
        if fix > 0.5:
            text_center(d, bx + bw / 2, by + 20, "Fale conosco", font("Bold", 34), WHITE)
        # mascara: recortar o que vazou para fora da tela
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rounded_rectangle((x0 - 18, y0 - 18, x0 + pw + 18, y0 + ph + 18), 62, fill=255)
        if fix < 0.98:
            # quando quebrado, deixa vazar (sem recorte); quando arrumado, recorta
            pass
        else:
            a = lay.getchannel("A")
            lay.putalpha(Image.composite(a, Image.new("L", (W, H), 0), mask))
    fr.layer(p, phone)

    # selo de status
    def badge(d, _):
        ok = fix > 0.5
        s = "ARRUMADO" if ok else "QUEBRADO"
        c = GREEN if ok else RED
        f = font("Black", 40)
        w = d.textlength(s, font=f) + 70
        x, y = W / 2 - w / 2, 1560
        d.rounded_rectangle((x, y, x + w, y + 74), 37, fill=c)
        text_center(d, W / 2, y + 14, s, f, WHITE)
    fr.layer(ease_out(prog(t, 1.0, 0.4)), badge)

    caption(fr, t, 4.0, "A maioria dos seus clientes chega pelo celular.", 1670, WHITE, 46)
    return fr


CODE = [
    ('<a ', ACCENT), ('href', (255, 196, 110)), ('="wa.me/55..."', GREEN), ('\n', None),
    ('   class', (255, 196, 110)), ('="btn-contato"', GREEN), ('>', ACCENT), ('\n', None),
    ('  Fale com a gente', WHITE), ('\n', None),
    ('</a>', ACCENT),
]
CODE_LEN = sum(len(s) for s, _ in CODE)


def scene_contato(t, dur):
    fr = Frame()
    number_badge(fr, t, 0.05, "03", "Sem botão claro de contato")
    p = ease_out(prog(t, 0.6, 0.5))
    n = int(clamp((t - 1.0) / 2.4) * CODE_LEN)

    def editor(d, _):
        x0, y0, x1, y1 = 90, 830 + (1 - p) * 60, W - 90, 1190 + (1 - p) * 60
        d.rounded_rectangle((x0, y0, x1, y1), 24, fill=(12, 18, 36), outline=CARD_EDGE, width=3)
        for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
            d.ellipse((x0 + 28 + i * 36, y0 + 24, x0 + 50 + i * 36, y0 + 46), fill=c)
        d.text((x0 + 150, y0 + 20), "index.html", font=font("Medium", 26), fill=MUTED)
        f = font("mono", 40)
        cx, cy = x0 + 40, y0 + 90
        left = n
        lineno = 1
        d.text((x0 + 8, cy), "1", font=font("mono", 26), fill=(70, 85, 120))
        for s, c in CODE:
            if left <= 0:
                break
            part = s[:left]
            left -= len(s)
            if s == "\n":
                cx = x0 + 40
                cy += 60
                lineno += 1
                d.text((x0 + 8, cy + 8), str(lineno), font=font("mono", 26), fill=(70, 85, 120))
                continue
            d.text((cx, cy), part, font=f, fill=c)
            cx += d.textlength(part, font=f)
        if int(t * 2.5) % 2 == 0 or n < CODE_LEN:
            d.rectangle((cx + 2, cy + 4, cx + 6, cy + 48), fill=ACCENT)
    fr.layer(p, editor)

    # botao renderizado
    pb = prog(t, 3.7, 0.5)
    sb = ease_back(pb) if pb > 0 else 0
    click = prog(t, 4.6, 0.25)
    press = 1 - 0.06 * math.sin(math.pi * click)

    def button(d, _):
        bw, bh = 640 * sb * press, 130 * sb * press
        cx, cy = W / 2, 1330
        if bw < 4:
            return
        bc = (90, 235, 150) if 0 < click < 1 else GREEN
        d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), bh / 2, fill=bc)
        f = font("ExtraBold", max(8, int(50 * sb * press)))
        w = d.textlength("Fale com a gente", font=f)
        d.text((cx - w / 2, cy - 30 * sb * press), "Fale com a gente", font=f, fill=WHITE)
        # cursor
        if t > 4.0:
            mp = ease_out(prog(t, 4.0, 0.6))
            mx = cx + 420 - 240 * mp
            my = cy + 200 - 170 * mp
            d.polygon([(mx, my), (mx, my + 70), (mx + 18, my + 54), (mx + 32, my + 84),
                       (mx + 44, my + 78), (mx + 30, my + 48), (mx + 54, my + 46)],
                      fill=WHITE, outline=BG1)
    fr.layer(clamp(pb * 2), button)

    caption(fr, t, 5.0, "Se não acham como falar com você, vão para o concorrente.", 1520, WHITE, 46)
    return fr


def scene_cta(t, dur):
    fr = Frame()
    caption(fr, t, 0.1, "Seu site tem algum desses sinais?", 560, WHITE, 78, "ExtraBold")
    p = prog(t, 0.9, 0.5)
    s = ease_back(p) if p > 0 else 0

    def big(d, _):
        size = max(8, int(130 * s))
        text_center(d, W / 2, 820 + (130 - size) / 2, "A gente", font("Black", size), WHITE)
        text_center(d, W / 2, 960 + (130 - size) / 2, "resolve.", font("Black", size), ACCENT)
    fr.layer(clamp(p * 2), big)

    pp = ease_out(prog(t, 1.8, 0.5))

    def pill(d, _):
        f = font("Bold", 44)
        s1 = "Comente SITE ou chame no direct"
        w = d.textlength(s1, font=f) + 90
        x, y = W / 2 - w / 2, 1220 + (1 - pp) * 40
        d.rounded_rectangle((x, y, x + w, y + 100), 50, fill=ACCENT)
        text_center(d, W / 2, y + 24, s1, f, BG1)
    fr.layer(pp, pill)

    ph = ease_out(prog(t, 2.5, 0.5))

    def handle(d, _):
        text_center(d, W / 2, 1420, HANDLE, font("Bold", 56), WHITE)
        text_center(d, W / 2, 1500, "Sites • Sistemas • Automações", font("Medium", 40), MUTED)
    fr.layer(ph, handle)
    return fr


SCENES = [
    ("01_hook", scene_hook, 3.4),
    ("02_lento", scene_lento, 6.0),
    ("03_celular", scene_celular, 6.2),
    ("04_contato", scene_contato, 6.8),
    ("05_cta", scene_cta, 5.0),
]

FADE = 0.25


def render_frame(i, t):
    name, fn, dur = SCENES[i]
    fr = fn(t, dur)
    chrome(fr, i, len(SCENES), t, dur)
    img = fr.img
    # fade de entrada/saida do conteudo (exceto o primeiro quadro do video)
    a = 1.0
    if i > 0 and t < FADE:
        a = t / FADE
    if i < len(SCENES) - 1 and t > dur - FADE:
        a = min(a, (dur - t) / FADE)
    if a < 1:
        img = Image.blend(BG, img, clamp(a))
    return img.convert("RGB")


def render_scene(i):
    name, fn, dur = SCENES[i]
    tmp = f"{OUT}/{name}.tmp.mp4"
    final = f"{OUT}/{name}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(round(dur * FPS))
    for k in range(nf):
        proc.stdin.write(render_frame(i, k / FPS).tobytes())
    proc.stdin.close()
    if proc.wait() == 0:
        os.replace(tmp, final)
        print("ok", final)


if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for spec in sys.argv[2:]:
            i, t = spec.split("@")
            render_frame(int(i), float(t)).save(f"{OUT}/prev_{i}_{t}.png")
    elif sys.argv[1] == "render":
        for i in range(len(SCENES)):
            render_scene(i)
