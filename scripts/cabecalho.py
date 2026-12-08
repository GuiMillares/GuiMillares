"""Gera o cabeçalho do perfil em duas versões, uma para o tema claro e outra para o escuro do GitHub.

As cores são as do techmc.com.br: índigo no claro e ciano no escuro. O logo e a fonte (IBM Plex Sans)
vão dentro do SVG, porque o GitHub mostra o arquivo como imagem e imagem não carrega nada de fora.

Rodar de novo só quando mudar texto ou cor:  python scripts/cabecalho.py
"""

import base64
import math
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "cabecalho"

LARGURA, ALTURA = 1200, 300
INCLINACAO = math.tan(math.radians(12))  # a mesma do itálico do logo

TEMAS = {
    "claro": {"fundo": "#F8F8F6", "borda": "#E4E4DF", "texto": "#161619", "apagado": "#5E5E66", "marca": "#5149E9"},
    "escuro": {"fundo": "#0B0E14", "borda": "#1D2531", "texto": "#E7EAEE", "apagado": "#8B95A5", "marca": "#00FFFF"},
}

NOME = "Guilherme Millares"
CARGO = "CEO da Castro Tech, em Diadema (SP)"
FRASE = "Sites, apps e streaming de rádio para negócios locais."


def embutir(arquivo: Path, tipo: str) -> str:
    return f"data:{tipo};base64,{base64.b64encode(arquivo.read_bytes()).decode()}"


def cortina(id_: str, x0: float, x1: float, topo: float, base: float, comeca: float, dura: float, total: float) -> str:
    """Recorte inclinado que abre da esquerda para a direita, como o itálico do logo.

    O polígono final cobre o elemento inteiro. A animação começa com ele deslocado para a esquerda,
    fora do elemento, e o leva até a posição final. Sem SMIL, nada se move e o elemento aparece inteiro.
    """
    d = INCLINACAO * (base - topo)
    direita = x1 + d + 12
    esquerda = -200
    pontos = f"{esquerda},{topo} {direita},{topo} {direita - d},{base} {esquerda - d},{base}"
    inicio = x0 - direita - 4
    k = comeca / total
    k2 = (comeca + dura) / total
    return (
        f'<clipPath id="{id_}"><polygon points="{pontos}">'
        f'<animateTransform attributeName="transform" type="translate" dur="{total}s" fill="freeze" '
        f'values="{inicio:.1f} 0;{inicio:.1f} 0;0 0;0 0" keyTimes="0;{k:.3f};{k2:.3f};1" '
        f'calcMode="spline" keySplines="0 0 1 1;0.2 0.7 0.3 1;0 0 1 1"/>'
        f"</polygon></clipPath>"
    )


def hexagono(cx: float, cy: float, r: float) -> str:
    """Hexágono de ponta para cima, como o contorno do logo."""
    pontos = []
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        pontos.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pontos)


def svg(tema: str) -> str:
    c = TEMAS[tema]
    fonte = embutir(PASTA / "fonte" / "IBMPlexSans-latin.woff2", "font/woff2")
    logo = embutir(PASTA / f"logo-{tema}.png", "image/png")

    total = 2.2
    logo_alt = 116
    logo_larg = round(logo_alt * 418 / 152)
    logo_x, logo_y = 64, (ALTURA - logo_alt) / 2
    texto_x = 472

    hx, hy, hr = 1150, 150, 150
    perimetro = 6 * hr

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LARGURA} {ALTURA}" width="{LARGURA}" height="{ALTURA}" role="img" aria-labelledby="t">
<title id="t">{NOME}, {CARGO}</title>
<style>
@font-face {{ font-family: "Plex"; src: url({fonte}) format("woff2"); font-weight: 100 700; }}
text {{ font-family: "Plex", "IBM Plex Sans", "Segoe UI", Helvetica, Arial, sans-serif; }}
.nome {{ font-size: 54px; font-weight: 600; letter-spacing: -0.6px; fill: {c["texto"]}; }}
.cargo {{ font-size: 27px; font-weight: 500; fill: {c["texto"]}; }}
.frase {{ font-size: 21px; font-weight: 400; fill: {c["apagado"]}; }}
</style>
<defs>
<clipPath id="cartao"><rect x="1" y="1" width="{LARGURA - 2}" height="{ALTURA - 2}" rx="18"/></clipPath>
{cortina("c-logo", logo_x, logo_x + logo_larg, logo_y, logo_y + logo_alt, 0.1, 0.75, total)}
{cortina("c-nome", texto_x, texto_x + 560, 86, 150, 0.35, 0.7, total)}
{cortina("c-cargo", texto_x, texto_x + 520, 152, 196, 0.55, 0.6, total)}
{cortina("c-frase", texto_x, texto_x + 600, 200, 236, 0.7, 0.6, total)}
</defs>
<rect x="1" y="1" width="{LARGURA - 2}" height="{ALTURA - 2}" rx="18" fill="{c["fundo"]}" stroke="{c["borda"]}" stroke-width="2"/>
<g clip-path="url(#cartao)">
<polygon points="{hexagono(hx, hy, hr)}" fill="none" stroke="{c["marca"]}" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="{perimetro}">
<animate attributeName="stroke-dashoffset" dur="{total}s" fill="freeze" values="{perimetro};{perimetro};0" keyTimes="0;0.15;1" calcMode="spline" keySplines="0 0 1 1;0.3 0.6 0.3 1"/>
</polygon>
<polygon points="{hexagono(hx, hy, hr - 26)}" fill="{c["marca"]}" fill-opacity="0.06"/>
</g>
<line x1="{texto_x - 36}" y1="{logo_y + 6}" x2="{texto_x - 36}" y2="{logo_y + logo_alt - 6}" stroke="{c["borda"]}" stroke-width="2"/>
<g clip-path="url(#c-logo)"><image href="{logo}" x="{logo_x}" y="{logo_y:.0f}" width="{logo_larg}" height="{logo_alt}"/></g>
<g clip-path="url(#c-nome)"><text class="nome" x="{texto_x}" y="136">{NOME}</text></g>
<g clip-path="url(#c-cargo)"><text class="cargo" x="{texto_x + 2}" y="184">{CARGO}</text></g>
<g clip-path="url(#c-frase)"><text class="frase" x="{texto_x + 2}" y="222">{FRASE}</text></g>
</svg>
"""


if __name__ == "__main__":
    for tema in TEMAS:
        destino = PASTA / f"{tema}.svg"
        destino.write_text(svg(tema), encoding="utf-8")
        print(destino.relative_to(RAIZ), f"{destino.stat().st_size // 1024} KB")
