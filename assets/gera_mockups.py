#!/usr/bin/env python3
"""
Gera os 4 mockups fictícios do CAPACIDADES.md (blocos 2-4-... sem print real)
a partir da especificação EXATA da Mel (29/11/2026). 100% Pillow, zero IA,
zero dado real -- cada número/nome foi escolhido por ela deliberadamente
para não coincidir com nada real do projeto (ver relatório dela).

Paleta: tokens reais do redesenho do COE em produção (dashboard-app
v2.100+), não a paleta de carrossel/post -- mantém a vitrine coerente com
os 2 prints reais já usados (Painel Operacional, Escritório Vivo).

    python3 gera_mockups.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent
FONTS = Path("/root/kelly-agente/.claude/context/assets/fonts")
POPPINS_DIR = Path(
    "/root/.claude/skills/synced/20f68c5a-c13b-47ea-b83d-2396adee0aa7_"
    "6e77043f-1661-4380-9e2c-1a823a6f73b6/mind7-reels/assets/fonts"
)

W, H = 1600, 900

# paleta (tokens --mind7-dark-*)
BG0 = "#070B11"
BG1 = "#0D131C"
BG2 = "#141C28"
BORDER = "#1E2A38"
ACCENT = "#0CB4FC"
ACCENT_PRESS = "#0C90FC"
ACCENT_DEEP = "#0C60CC"
TEXT = "#E8EEF4"
TEXT_MUTED = "#8CA0B3"
OK = "#8FD84A"
ATENCAO = "#F9D354"


def rgb(hexstr):
    hexstr = hexstr.lstrip("#")
    return tuple(int(hexstr[i:i + 2], 16) for i in (0, 2, 4))


_cache = {}


def font(weight, size):
    key = (weight, size)
    if key in _cache:
        return _cache[key]
    path = {
        "poppins800": POPPINS_DIR / "Poppins-Bold.ttf",
        "poppins700": POPPINS_DIR / "Poppins-Bold.ttf",
        "inter400": FONTS / "Inter-Variable.ttf",
        "inter600": FONTS / "Inter-Variable.ttf",
        "inter700": FONTS / "Inter-Variable.ttf",
    }[weight]
    f = ImageFont.truetype(str(path), size)
    _cache[key] = f
    return f


def text(draw, xy, s, f, fill, anchor="la"):
    draw.text(xy, s, font=f, fill=rgb(fill), anchor=anchor)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(
        box, radius=radius,
        fill=rgb(fill) if fill else None,
        outline=rgb(outline) if outline else None,
        width=width,
    )


def pill(draw, x, y, s, f, text_color, bg, border=None, padx=16, pady=8, anchor_right=None):
    tw = text_w(draw, s, f)
    th = f.size
    w = tw + padx * 2
    h = th + pady * 2
    if anchor_right is not None:
        x = anchor_right - w
    rrect(draw, (x, y, x + w, y + h), radius=h / 2, fill=bg, outline=border, width=1 if border else 0)
    text(draw, (x + padx, y + h / 2), s, f, text_color, anchor="lm")
    return x, y, x + w, y + h


def dot(draw, cx, cy, r, color):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgb(color))


def topbar(draw, titulo):
    rrect(draw, (0, 0, W, 72), radius=0, fill=BG1)
    draw.line((0, 72, W, 72), fill=rgb(BORDER), width=1)
    rrect(draw, (32, 20, 64, 52), radius=8, fill=ACCENT_DEEP)
    text(draw, (80, 36), titulo, font("poppins700", 18), TEXT, anchor="lm")
    pill(draw, 0, 20, "Dados ilustrativos", font("inter600", 13), TEXT_MUTED, BG2, BORDER, anchor_right=W - 32)


def footer(draw):
    msg = "Mockup ilustrativo — nomes, valores e métricas são fictícios, sem relação com dados reais da Mind7 Digital."
    f = font("inter400", 12)
    w = text_w(draw, msg, f)
    text(draw, (W - 32 - w, H - 28), msg, f, TEXT_MUTED, anchor="la")


def base_canvas():
    img = Image.new("RGB", (W, H), rgb(BG0))
    return img, ImageDraw.Draw(img)


# ---------------------------------------------------------------------------
# Bloco 1 — CRM / funil comercial
# ---------------------------------------------------------------------------
def gera_crm():
    img, d = base_canvas()
    topbar(d, "CRM — Funil Comercial")

    colunas = [
        ("Lead capturado", "12", ACCENT, [
            ("Cliente Exemplo A", "contato-a@exemplo.com", "Novo"),
            ("Lead Teste B", "fulano-b@exemplo.com", "Novo"),
            ("Contato Fictício C", "ciclano-c@exemplo.com", "Novo"),
        ]),
        ("Em conversa", "7", ATENCAO, [
            ("Cliente Exemplo D", "Última interação: 2 dias", "Respondendo"),
            ("Lead Teste E", "Última interação: 1 dia", "Respondendo"),
        ]),
        ("Proposta enviada", "4", ACCENT_PRESS, [
            ("Cliente Exemplo F", "Proposta: Produto A — R$100", "Aguardando"),
            ("Lead Teste G", "Proposta: Curso Exemplo — R$250", "Aguardando"),
        ]),
        ("Fechado", "2", OK, [
            ("Cliente Exemplo H", "Venda: Produto A — R$100", "Fechado"),
            ("Lead Teste I", "Venda: Curso Exemplo — R$250", "Fechado"),
        ]),
    ]

    x0, gap, col_w = 32, 24, 366
    y0 = 104
    for i, (titulo, badge, cor, cards) in enumerate(colunas):
        cx = x0 + i * (col_w + gap)
        text(d, (cx, y0 + 10), titulo, font("poppins700", 15), TEXT, anchor="la")
        pill(d, cx, y0 - 6, badge, font("inter700", 13), ACCENT, BG2, BORDER, anchor_right=cx + col_w)
        rrect(d, (cx, y0 + 44, cx + col_w, y0 + 48), radius=2, fill=cor)
        cy = y0 + 64
        for nome, sub, chip in cards:
            rrect(d, (cx, cy, cx + col_w, cy + 108), radius=12, fill=BG1, outline=BORDER, width=1)
            text(d, (cx + 16, cy + 16), nome, font("inter700", 15), TEXT, anchor="la")
            text(d, (cx + 16, cy + 44), sub, font("inter400", 13), TEXT_MUTED, anchor="la")
            chip_bg = cor
            chip_txt = "#070B11" if cor in (ACCENT, ATENCAO, OK) else "#FFFFFF"
            pill(d, cx + 16, cy + 72, chip, font("inter600", 11), chip_txt, chip_bg)
            cy += 108 + 16

    footer(d)
    img.save(RAIZ / "mockup-crm.png", "PNG")
    print("OK: mockup-crm.png")


# ---------------------------------------------------------------------------
# Bloco 2 — Calendário editorial
# ---------------------------------------------------------------------------
def gera_calendario():
    img, d = base_canvas()
    topbar(d, "Calendário Editorial — Semana de Exemplo")

    dias = [
        ("DOM 1", None),
        ("SEG 2", ("Rede Social A", "Conteúdo Exemplo 1", "Publicado", ACCENT)),
        ("TER 3", ("Blog Exemplo", "Conteúdo Exemplo 2", "Aprovado", OK)),
        ("QUA 4", ("Rede Social B", "Conteúdo Exemplo 3", "Aguardando aprovação", ATENCAO)),
        ("QUI 5", ("Vídeo Exemplo", "Conteúdo Exemplo 4", "Aprovado", OK)),
        ("SEX 6", ("Rede Social A", "Conteúdo Exemplo 5", "Publicado", ACCENT)),
        ("SÁB 7", None),
    ]

    x0, gap, col_w = 32, 16, 205
    y0 = 104
    for i, (label, conteudo) in enumerate(dias):
        cx = x0 + i * (col_w + gap)
        text(d, (cx, y0 + 14), label, font("poppins700", 14), TEXT, anchor="la")
        card_y = y0 + 56
        if conteudo is None:
            draw_dashed_rect(d, (cx, card_y, cx + col_w, card_y + 160), BORDER)
            msg = "Sem conteúdo\nagendado"
            for li, line in enumerate(msg.split("\n")):
                f = font("inter400", 13)
                w = text_w(d, line, f)
                text(d, (cx + col_w / 2 - w / 2, card_y + 65 + li * 18), line, f, TEXT_MUTED, anchor="la")
        else:
            canal, titulo, status, cor = conteudo
            rrect(d, (cx, card_y, cx + col_w, card_y + 160), radius=12, fill=BG1, outline=BORDER, width=1)
            text(d, (cx + 16, card_y + 16), canal.upper(), font("inter600", 11), TEXT_MUTED, anchor="la")
            # título quebrado em até 2 linhas simples
            text(d, (cx + 16, card_y + 44), titulo, font("inter700", 14), TEXT, anchor="la")
            chip_txt = "#070B11" if cor in (ACCENT, ATENCAO, OK) else "#FFFFFF"
            pill(d, cx + 16, card_y + 110, status, font("inter600", 11), chip_txt, cor)

    # legenda
    ly = 820
    legenda = [("Aprovado", OK), ("Publicado", ACCENT), ("Aguardando aprovação", ATENCAO)]
    lx = 32
    for label, cor in legenda:
        chip_txt = "#070B11"
        _, _, x1, _ = pill(d, lx, ly, label, font("inter600", 12), chip_txt, cor)
        lx = x1 + 16

    footer(d)
    img.save(RAIZ / "mockup-calendario.png", "PNG")
    print("OK: mockup-calendario.png")


def draw_dashed_rect(d, box, color, dash=8, gap=6, radius=12, width=1):
    x0, y0, x1, y1 = box
    # aproxima retângulo tracejado desenhando segmentos nas 4 bordas
    def segs(a, b):
        cur = a
        while cur < b:
            yield cur, min(cur + dash, b)
            cur += dash + gap
    for sx, ex in segs(x0 + radius, x1 - radius):
        d.line((sx, y0, ex, y0), fill=rgb(color), width=width)
        d.line((sx, y1, ex, y1), fill=rgb(color), width=width)
    for sy, ey in segs(y0 + radius, y1 - radius):
        d.line((x0, sy, x0, ey), fill=rgb(color), width=width)
        d.line((x1, sy, x1, ey), fill=rgb(color), width=width)


# ---------------------------------------------------------------------------
# Bloco 3 — Painel de redes
# ---------------------------------------------------------------------------
def gera_redes():
    img, d = base_canvas()
    topbar(d, "Painel de Redes — Visão Geral")

    canais = [
        ("Rede A", ACCENT, "1.000", "Seguidores", "2.500", "Visualizações (7 dias)"),
        ("Rede B", ACCENT_PRESS, "1.500", "Seguidores", "3.000", "Visualizações (7 dias)"),
        ("Grupo WhatsApp", "#0084B4", "500", "Membros", "1.000", "Mensagens enviadas (7 dias)"),
        ("Canal de Vídeo", ACCENT_DEEP, "2.000", "Inscritos", "5.000", "Visualizações (7 dias)"),
    ]

    x0, gap, col_w = 32, 24, 366
    y0 = 140
    for i, (nome, cor, m1, l1, m2, l2) in enumerate(canais):
        cx = x0 + i * (col_w + gap)
        rrect(d, (cx, y0, cx + col_w, y0 + 320), radius=12, fill=BG1, outline=BORDER, width=1)
        dot(d, cx + 24 + 8, y0 + 24 + 8, 8, cor)
        text(d, (cx + 24 + 24, y0 + 24 + 8), nome, font("poppins700", 16), TEXT, anchor="lm")

        text(d, (cx + 24, y0 + 70), m1, font("poppins800", 44), TEXT, anchor="la")
        text(d, (cx + 24, y0 + 130), l1, font("inter400", 13), TEXT_MUTED, anchor="la")
        d.line((cx + 24, y0 + 164, cx + col_w - 24, y0 + 164), fill=rgb(BORDER), width=1)
        text(d, (cx + 24, y0 + 180), m2, font("poppins700", 28), TEXT, anchor="la")
        text(d, (cx + 24, y0 + 222), l2, font("inter400", 13), TEXT_MUTED, anchor="la")

    rrect(d, (32, 520, 1568, 640), radius=20, fill=BG1, outline=BORDER, width=1)
    msg = "Total de publicações na semana: 12"
    f = font("poppins700", 24)
    w = text_w(d, msg, f)
    text(d, (800 - w / 2, 580), msg, f, TEXT, anchor="lm")

    footer(d)
    img.save(RAIZ / "mockup-redes.png", "PNG")
    print("OK: mockup-redes.png")


# ---------------------------------------------------------------------------
# Bloco 4 — Catálogo de produtos
# ---------------------------------------------------------------------------
def gera_catalogo():
    img, d = base_canvas()
    topbar(d, "Catálogo de Produtos — Exemplo")

    cols = [("PRODUTO", 32, 500), ("FORMATO", 532, 300), ("PREÇO", 832, 250), ("ETAPA DO FUNIL", 1082, 486)]
    y0 = 140
    rrect(d, (32, y0, 1568, y0 + 48), radius=12, fill=BG1)
    for label, x, _ in cols:
        text(d, (x, y0 + 24), label, font("inter700", 13), TEXT_MUTED, anchor="lm")

    linhas = [
        ("Produto A", "E-book", "R$100", "Topo de funil", ACCENT),
        ("Curso Exemplo", "Curso online", "R$250", "Produto principal", ACCENT_PRESS),
        ("Produto B", "Mentoria", "R$500", "Upsell", ATENCAO),
        ("Assinatura Exemplo", "Clube de conteúdo", "R$40/mês", "Recorrência", OK),
    ]
    ry = y0 + 56
    for nome, formato, preco, etapa, cor in linhas:
        rrect(d, (32, ry, 1568, ry + 88), radius=12, fill=BG1, outline=BORDER, width=1)
        text(d, (32 + 20, ry + 44), nome, font("inter700", 15), TEXT, anchor="lm")
        text(d, (532 + 20, ry + 44), formato, font("inter400", 14), TEXT_MUTED, anchor="lm")
        text(d, (832 + 20, ry + 44), preco, font("poppins700", 18), ACCENT, anchor="lm")
        dot(d, 1082 + 20 + 5, ry + 44, 5, cor)
        text(d, (1082 + 20 + 20, ry + 44), etapa, font("inter400", 14), TEXT, anchor="lm")
        ry += 88 + 8

    rrect(d, (32, 600, 1568, 680), radius=20, fill=BG1, outline=BORDER, width=1)
    msg = "4 produtos cadastrados · Receita estimada do catálogo: R$890"
    f = font("poppins700", 22)
    w = text_w(d, msg, f)
    text(d, (800 - w / 2, 640), msg, f, TEXT, anchor="lm")

    footer(d)
    img.save(RAIZ / "mockup-catalogo.png", "PNG")
    print("OK: mockup-catalogo.png")


if __name__ == "__main__":
    gera_crm()
    gera_calendario()
    gera_redes()
    gera_catalogo()
