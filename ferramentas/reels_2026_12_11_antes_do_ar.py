"""Reels 11/12/2026 - bastidores: o que checamos antes do site ir pro ar (versao curta, ~16 s).
python3 reels_2026_12_11_antes_do_ar.py preview <dir> 0@2 ...
python3 reels_2026_12_11_antes_do_ar.py render <workdir>"""
from reels_base import *

FINAL = "../reels/2026-12-11-reels-antes-do-ar.mp4"


def scene_hook(t, dur):
    fr = Frame()
    items = [(0.05, "O QUE A GENTE CONFERE", font("Bold", 52), ACCENT, 640),
             (0.35, "ANTES DO SEU", font("Black", 110), WHITE, 740),
             (0.6, "SITE IR", font("Black", 150), WHITE, 870),
             (0.85, "PRO AR?", font("Black", 150), GREEN, 1040)]
    for st, s, f, c, y in items:
        p = prog(t, st, 0.4)
        e = ease_out(p)
        fr.layer(clamp(p * 1.6), lambda d, _, s=s, f=f, c=c, y=y, e=e: text_center(d, W / 2, y + (1 - e) * 60, s, f, c))
    return fr


CODE = [('<section ', ACCENT), ('id', (255, 196, 110)), ('="contato"', GREEN), ('>', ACCENT), ('\n', None),
        ('  <h2>', ACCENT), ('Fale com a gente', WHITE), ('</h2>', ACCENT), ('\n', None),
        ('  <a ', ACCENT), ('href', (255, 196, 110)), ('="wa.me/..."', GREEN), ('>', ACCENT), ('\n', None),
        ('    WhatsApp', WHITE), ('\n', None), ('  </a>', ACCENT), ('\n', None), ('</section>', ACCENT)]
CODE_LEN = sum(len(s) for s, _ in CODE)


def scene_code(t, dur):
    fr = Frame()
    caption(fr, t, 0.05, "Bastidores de um projeto", 330, ACCENT, 46, "Bold")
    caption(fr, t, 0.2, "Código escrito e revisado", 410, WHITE, 64, "ExtraBold")
    p = ease_out(prog(t, 0.4, 0.4))
    n = int(clamp((t - 0.7) / 2.6) * CODE_LEN)

    def editor(d, _):
        x0, y0, x1, y1 = 70, 640 + (1 - p) * 60, W - 70, 1200 + (1 - p) * 60
        d.rounded_rectangle((x0, y0, x1, y1), 24, fill=(12, 18, 36), outline=CARD_EDGE, width=3)
        for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
            d.ellipse((x0 + 28 + i * 36, y0 + 24, x0 + 50 + i * 36, y0 + 46), fill=c)
        d.text((x0 + 150, y0 + 20), "index.html", font=font("Medium", 26), fill=MUTED)
        f = font("mono", 36)
        cx, cy, left, ln = x0 + 70, y0 + 90, n, 1
        d.text((x0 + 22, cy + 6), "1", font=font("mono", 26), fill=(70, 85, 120))
        for s, c in CODE:
            if left <= 0:
                break
            part = s[:left]
            left -= len(s)
            if s == "\n":
                cx, cy, ln = x0 + 70, cy + 64, ln + 1
                d.text((x0 + 22, cy + 6), str(ln), font=font("mono", 26), fill=(70, 85, 120))
                continue
            d.text((cx, cy), part, font=f, fill=c)
            cx += d.textlength(part, font=f)
        if int(t * 2.5) % 2 == 0 or n < CODE_LEN:
            d.rectangle((cx + 2, cy + 4, cx + 6, cy + 44), fill=ACCENT)
    fr.layer(p, editor)
    return fr


ITEMS = ["Abre bem no celular", "Carrega rápido", "WhatsApp funcionando", "Pronto para o Google"]


def scene_checklist(t, dur):
    fr = Frame()
    caption(fr, t, 0.05, "Checklist antes de publicar", 380, WHITE, 70, "ExtraBold")
    for k, s in enumerate(ITEMS):
        st = 0.5 + k * 0.85
        p = ease_out(prog(t, st, 0.4))
        ok = prog(t, st + 0.4, 0.3)

        def draw(d, _, k=k, s=s, p=p, ok=ok):
            y = 640 + k * 190 + (1 - p) * 40
            x0, x1 = 100, W - 100
            d.rounded_rectangle((x0, y, x1, y + 150), 30, fill=CARD, outline=GREEN if ok >= 1 else CARD_EDGE, width=3)
            cx, cy, r = x0 + 75, y + 75, 38
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GREEN, width=5)
            if ok > 0:
                rr = r * ease_back(ok)
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=GREEN)
                if ok >= 1:
                    d.line((cx - 16, cy, cx - 4, cy + 14, cx + 18, cy - 12), fill=BG1, width=9)
            d.text((x0 + 150, y + 48), s, font=font("Bold", 46), fill=WHITE)
        fr.layer(p, draw)
    return fr


def scene_cta(t, dur):
    fr = Frame()
    pb = clamp((t - 0.2) / 1.4)

    def bar(d, _):
        x0, x1, y = 140, W - 140, 560
        label = "Publicando..." if pb < 1 else "NO AR"
        col = ACCENT if pb < 1 else GREEN
        text_center(d, W / 2, y - 120, label, font("Black", 90), col)
        d.rounded_rectangle((x0, y, x1, y + 30), 15, fill=(44, 60, 100))
        d.rounded_rectangle((x0, y, x0 + (x1 - x0) * ease_out(pb), y + 30), 15, fill=col)
    fr.layer(1, bar)
    caption(fr, t, 1.8, "E depois da entrega, a gente continua por perto.", 720, WHITE, 52, "Bold")
    pp = ease_out(prog(t, 2.4, 0.5))

    def pill(d, _):
        f = font("Bold", 46)
        s1 = "Quer o seu? Chame no direct"
        w = d.textlength(s1, font=f) + 90
        x, y = W / 2 - w / 2, 1000 + (1 - pp) * 40
        d.rounded_rectangle((x, y, x + w, y + 104), 52, fill=ACCENT)
        text_center(d, W / 2, y + 25, s1, f, BG1)
        text_center(d, W / 2, 1180, HANDLE, font("Bold", 56), WHITE)
        text_center(d, W / 2, 1260, "Sites • Sistemas • Automações", font("Medium", 40), MUTED)
    fr.layer(pp, pill)
    return fr


SCENES = [
    ("01_hook", scene_hook, 2.6),
    ("02_code", scene_code, 3.8),
    ("03_check", scene_checklist, 4.6),
    ("04_cta", scene_cta, 4.6),
]

if __name__ == "__main__":
    main(SCENES, FINAL)
