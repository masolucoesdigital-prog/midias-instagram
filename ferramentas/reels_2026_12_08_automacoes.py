"""Reels 08/12/2026 - 3 tarefas para parar de fazer na mao.
python3 reels_2026_12_08_automacoes.py preview <dir> 0@2.5 1@4 ...
python3 reels_2026_12_08_automacoes.py render <workdir>"""
from reels_base import *

FINAL = "../reels/2026-12-08-reels-3-automacoes.mp4"


def scene_hook(t, dur):
    fr = Frame()
    items = [(0.1, "3 TAREFAS QUE VOCÊ", font("Bold", 54), ACCENT, 600),
             (0.4, "PODE PARAR", font("Black", 130), WHITE, 700),
             (0.7, "DE FAZER", font("Black", 130), WHITE, 850),
             (1.0, "NA MÃO", font("Black", 150), GREEN, 1010)]
    for st, s, f, c, y in items:
        p = prog(t, st, 0.45)
        e = ease_out(p)
        fr.layer(clamp(p * 1.5), lambda d, _, s=s, f=f, c=c, y=y, e=e: text_center(d, W / 2, y + (1 - e) * 60, s, f, c))
    p = ease_out(prog(t, 1.7, 0.5))
    fr.layer(p, lambda d, _: text_center(d, W / 2, 1290, "veja qual faz sentido para você", font("Medium", 44), MUTED))
    return fr


def check(d, cx, cy, r, color):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    d.line((cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.35), fill=BG1, width=int(r * 0.28))


def cross(d, cx, cy, r, color):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    k = r * 0.4
    d.line((cx - k, cy - k, cx + k, cy + k), fill=WHITE, width=int(r * 0.25))
    d.line((cx - k, cy + k, cx + k, cy - k), fill=WHITE, width=int(r * 0.25))


def task_scene(num, title, antes, depois, frase):
    def scene(t, dur):
        fr = Frame()
        number_badge(fr, t, 0.05, num, title)
        # ANTES
        pa = ease_out(prog(t, 0.8, 0.5))
        strike = ease_out(prog(t, 2.1, 0.4))

        def row_antes(d, _):
            x0, y0, x1, y1 = 100, 820 + (1 - pa) * 50, W - 100, 1030 + (1 - pa) * 50
            d.rounded_rectangle((x0, y0, x1, y1), 28, fill=CARD, outline=RED, width=3)
            d.text((x0 + 40, y0 + 28), "ANTES", font=font("Black", 32), fill=RED)
            cross(d, x1 - 70, y0 + 48, 28, RED)
            f = font("SemiBold", 40)
            yy = y0 + 85
            for ln in wrap(antes, f, x1 - x0 - 80, d):
                d.text((x0 + 40, yy), ln, font=f, fill=MUTED)
                if strike > 0:
                    lw = d.textlength(ln, font=f) * strike
                    d.line((x0 + 40, yy + 26, x0 + 40 + lw, yy + 26), fill=RED, width=5)
                yy += 52
        fr.layer(pa, row_antes)
        # DEPOIS
        pd = ease_out(prog(t, 2.5, 0.5))

        def row_depois(d, _):
            x0, y0, x1, y1 = 100, 1070 + (1 - pd) * 50, W - 100, 1290 + (1 - pd) * 50
            d.rounded_rectangle((x0, y0, x1, y1), 28, fill=(16, 44, 40), outline=GREEN, width=3)
            d.text((x0 + 40, y0 + 28), "DEPOIS", font=font("Black", 32), fill=GREEN)
            check(d, x1 - 70, y0 + 48, 28, GREEN)
            f = font("Bold", 40)
            yy = y0 + 85
            for ln in wrap(depois, f, x1 - x0 - 80, d):
                d.text((x0 + 40, yy), ln, font=f, fill=WHITE)
                yy += 52
        fr.layer(pd, row_depois)
        caption(fr, t, 3.4, frase, 1360, ACCENT, 42)
        return fr
    return scene


def scene_cta(t, dur):
    fr = Frame()
    caption(fr, t, 0.1, "Qual dessas você automatizaria primeiro?", 540, WHITE, 74, "ExtraBold")
    p = prog(t, 0.9, 0.5)
    s = ease_back(p) if p > 0 else 0

    def big(d, _):
        size = max(8, int(104 * s))
        text_center(d, W / 2, 820 + (120 - size) / 2, "A gente", font("Black", size), WHITE)
        text_center(d, W / 2, 950 + (120 - size) / 2, "monta pra você.", font("Black", size), GREEN)
    fr.layer(clamp(p * 2), big)
    pp = ease_out(prog(t, 1.8, 0.5))

    def pill(d, _):
        f = font("Bold", 44)
        s1 = "Comente 1, 2 ou 3"
        w = d.textlength(s1, font=f) + 90
        x, y = W / 2 - w / 2, 1160 + (1 - pp) * 40
        d.rounded_rectangle((x, y, x + w, y + 100), 50, fill=ACCENT)
        text_center(d, W / 2, y + 24, s1, f, BG1)
    fr.layer(pp, pill)
    ph = ease_out(prog(t, 2.4, 0.5))

    def handle(d, _):
        text_center(d, W / 2, 1320, HANDLE, font("Bold", 56), WHITE)
        text_center(d, W / 2, 1400, "Sites • Sistemas • Automações", font("Medium", 40), MUTED)
    fr.layer(ph, handle)
    return fr


SCENES = [
    ("01_hook", scene_hook, 3.2),
    ("02_perguntas", task_scene("01", "Responder sempre as mesmas perguntas",
                                "Copiar e colar horário, preço e endereço o dia todo",
                                "Respostas automáticas no WhatsApp para as dúvidas comuns",
                                "Você só entra na conversa que importa."), 5.6),
    ("03_agenda", task_scene("02", "Confirmar agendamentos",
                             "Mandar mensagem cliente por cliente",
                             "Lembrete automático um dia antes, com botão para confirmar",
                             "Menos faltas e menos tempo no celular."), 5.6),
    ("04_relatorio", task_scene("03", "Montar relatórios",
                                "Juntar dados de várias planilhas toda semana",
                                "Um painel que se atualiza sozinho",
                                "Os números prontos quando você precisa."), 5.6),
    ("05_cta", scene_cta, 4.6),
]

if __name__ == "__main__":
    main(SCENES, FINAL)
