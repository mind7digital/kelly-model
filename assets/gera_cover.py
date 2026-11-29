#!/usr/bin/env python3
"""
Gera a imagem de capa (assets/cover.png) do repositório kelly-model.

Especificação exata da Mel (designer, 29/11/2026): rede hub-and-spoke
(1 nó central = orquestrador, 7 nós menores = agentes especializados,
linha só do satélite pro centro, nunca satélite-satélite). 100% Pillow/
numpy, zero API paga, mesmas primitivas (_gradiente_leve/grid técnico) já
aprovadas em produção em scripts/produz-imagens-mind7.py do repositório
kelly-agente -- reescritas aqui, standalone, porque este arquivo vive no
repositório kelly-model, não no kelly-agente.

Zero dado real: nenhum texto, nenhum logo, nenhuma mascote, nenhum print
de UI. Paleta fechada: #0C60CC (fundo), #0CB4FC (linhas/nós), #FFFFFF
(núcleo do hub, único branco cheio da peça).

Gera o master 1600x800 e o redimensiona (sem cortar, LANCZOS) para
1280x640 (medida exigida pelo "Social preview" do GitHub).

    python3 gera_cover.py
"""
import hashlib
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

LARGURA, ALTURA = 1600, 800
BASE = "#0C60CC"
LINHA = "#0CB4FC"
BRANCO = "#FFFFFF"
SEED_TEXTO = "kelly-model-cover"
ANGULO_GRADIENTE_GRAUS = 35
RAIZ = Path(__file__).resolve().parent


def hex_para_rgb(hex_cor):
    hex_cor = hex_cor.lstrip("#")
    return tuple(int(hex_cor[i:i + 2], 16) for i in (0, 2, 4))


def seed_de(texto):
    h = hashlib.sha256(texto.encode("utf-8")).digest()
    return int.from_bytes(h[:4], "big")


def gradiente_leve_diagonal_fixo(largura, altura, hex_base, angulo_graus, desvio=16):
    """Mesma lógica de _gradiente_leve do motor de produção, mas com ângulo
    FIXO (não sorteado) -- pedido explícito da Mel: reprodutibilidade byte-
    a-byte, sem variação entre execuções."""
    r0, g0, b0 = hex_para_rgb(hex_base)
    angulo = math.radians(angulo_graus)
    y_idx, x_idx = np.mgrid[0:altura, 0:largura].astype(np.float32)
    proj = x_idx * math.cos(angulo) + y_idx * math.sin(angulo)
    proj = proj - proj.min()
    maximo = proj.max()
    if maximo > 0:
        proj = proj / maximo
    fator = (proj - 0.5) * 2 * desvio  # fundo escuro clareia de leve no sentido do gradiente

    def canal(base):
        return np.clip(base + fator, 0, 255).astype(np.uint8)

    arr = np.dstack([canal(r0), canal(g0), canal(b0)])
    return Image.fromarray(arr, "RGB")


def desenha_grid_tecnico(draw, largura, altura, espaco=90, alpha=14):
    for x in range(0, largura, espaco):
        draw.line([(x, 0), (x, altura)], fill=(255, 255, 255, alpha), width=1)
    for y in range(0, altura, espaco):
        draw.line([(0, y), (largura, y)], fill=(255, 255, 255, alpha), width=1)


def desenha_rede_hub_and_spoke(draw, largura, altura, rnd):
    cor_linha = hex_para_rgb(LINHA)
    cor_branca = hex_para_rgb(BRANCO)

    cx, cy = int(largura * 0.58), int(altura * 0.45)
    raio_hub = int(largura * 0.11)

    n_satelites = 7
    raio_satelite = int(largura * 0.035)
    margem = raio_satelite + 20  # nunca deixa o nó/linha tocar a borda do canvas

    # raio horizontal/vertical calculados a partir do espaço real disponível
    # entre o centro (cx, cy) e a borda mais próxima em cada eixo -- evita
    # satélite cortado fora do canvas (achado no 1º render: a elipse
    # original ia além da borda superior/direita). Mínimo elevado pra 0.75
    # (2º render: satélite muito perto do centro sobrepunha o hexágono do
    # hub) -- nunca deixa o satélite cair dentro do raio do hub.
    rx_max = min(cx, largura - cx) - margem
    ry_max = min(cy, altura - cy) - margem
    rx_min, rx_max = rx_max * 0.75, rx_max * 0.95
    ry_min, ry_max = ry_max * 0.75, ry_max * 0.95

    satelites = []
    passo = 2 * math.pi / n_satelites
    for i in range(n_satelites):
        base_ang = i * passo
        jitter_ang = rnd.uniform(-passo * 0.28, passo * 0.28)
        ang = base_ang + jitter_ang
        rx = rnd.uniform(rx_min, rx_max)
        ry = rnd.uniform(ry_min, ry_max)
        sx = cx + rx * math.cos(ang)
        sy = cy + ry * math.sin(ang)
        satelites.append((sx, sy))

    # 1) linhas satélite -> hub (desenha antes dos nós, pra nó ficar por cima da linha)
    for sx, sy in satelites:
        draw.line([(sx, sy), (cx, cy)], fill=(*cor_linha, 55), width=2)

    # 2) nós satélite (hexágono outline + dot central)
    for sx, sy in satelites:
        draw.regular_polygon((sx, sy, raio_satelite), n_sides=6, rotation=rnd.uniform(0, 60),
                              outline=(*cor_linha, 70), width=2)
        r = 5
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(*cor_linha, 255))

    # 3) hub central (por último, fica no topo de tudo)
    draw.regular_polygon((cx, cy, raio_hub), n_sides=6, rotation=0,
                          outline=(*cor_linha, 90), width=3)
    r = 10
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*cor_branca, 255))


def gera_master():
    rnd = random.Random(seed_de(SEED_TEXTO))
    fundo = gradiente_leve_diagonal_fixo(LARGURA, ALTURA, BASE, ANGULO_GRADIENTE_GRAUS)

    overlay = Image.new("RGBA", (LARGURA, ALTURA), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    desenha_grid_tecnico(draw, LARGURA, ALTURA)
    desenha_rede_hub_and_spoke(draw, LARGURA, ALTURA, rnd)

    return Image.alpha_composite(fundo.convert("RGBA"), overlay).convert("RGB")


def main():
    master = gera_master()
    caminho_master = RAIZ / "cover.png"
    master.save(caminho_master, "PNG")
    print(f"OK: {caminho_master} ({master.width}x{master.height})")

    social = master.resize((1280, 640), Image.LANCZOS)
    caminho_social = RAIZ / "cover-social-preview.png"
    social.save(caminho_social, "PNG")
    print(f"OK: {caminho_social} ({social.width}x{social.height})")


if __name__ == "__main__":
    main()
