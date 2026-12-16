#!/usr/bin/env python3
"""Transforma um arquivo de stories (.md) em imagens prontas para postar.

Lê a tabela de telas do arquivo (o formato de conteudo/modelos/stories.md) e gera,
numa pasta com o mesmo nome do arquivo:
  - tela-1.png, tela-2.png, ...  (1080 x 1920, prontas para subir no Instagram)
  - index.html                  (página para ver todas as telas lado a lado,
                                 com a arte sugerida e o que adicionar no app)

Uso:
  python3 scripts/gerar_stories.py conteudo/exemplos/2026-12-16-saturno.md
  python3 scripts/gerar_stories.py conteudo/exemplos/2026-12-16-saturno.md --so-html

O rótulo pequeno no alto de cada tela é o campo 'selo' do frontmatter (ou, sem ele,
o 'assunto'). O papel de cada tela (Gancho, Pedido...) não aparece na imagem, porque
é só para quem escreve.

Cores e fontes vêm só de marca/tokens.json. O logo vem de marca/logo/monograma.svg.
Só usa a biblioteca padrão do Python. Para gerar os PNG precisa de um navegador
baseado em Chromium (Chrome, Edge, Brave ou Chromium). Se ele estiver num lugar
diferente, informe o caminho na variável NAVEGADOR. Sem navegador, o script gera
só o index.html, que já mostra as telas.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TOKENS = json.loads((RAIZ / "marca" / "tokens.json").read_text(encoding="utf-8"))
COR = TOKENS["cores"]
FONTE = TOKENS["fontes"]
MONOGRAMA = (RAIZ / "marca" / "logo" / "monograma.svg").read_text(encoding="utf-8")

LARGURA, ALTURA = 1080, 1920
# Faixas que a interface do Instagram cobre (topo e base): o texto fica fora delas.
SEGURO_TOPO, SEGURO_BASE = 260, 340
# Cor do brilho de fundo de cada tela, em rodízio, para dar ritmo à sequência.
HALOS = ["ouro-kapton", "azul-instrumento", "roxo-fosco", "petroleo-fosco", "rosa-fosco"]
GOOGLE_FONTS = (
    "https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700"
    "&family=IBM+Plex+Mono:wght@500&family=Source+Sans+3:wght@400;600&display=swap"
)

NAVEGADORES = [
    os.environ.get("NAVEGADOR", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    *(shutil.which(n) or "" for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge")),
]


# ---------- leitura do .md ----------

def ler_frontmatter(texto: str) -> dict:
    dados = {}
    if texto.startswith("---\n"):
        bloco = texto.split("\n---", 1)[0]
        for linha in bloco.splitlines()[1:]:
            if ":" in linha and not linha.startswith(" "):
                chave, valor = linha.split(":", 1)
                dados[chave.strip()] = valor.strip()
    return dados


def limpar(celula: str) -> str:
    """Tira a marcação Markdown de uma célula da tabela."""
    celula = celula.strip()
    celula = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", celula)  # links
    celula = re.sub(r"[`*_]", "", celula)
    return "" if celula in {"—", "-", "–"} else celula


def ler_telas(texto: str) -> list[dict]:
    """Acha a primeira tabela com colunas 'Tela' e 'Texto' e devolve uma tela por linha."""
    colunas: list[str] | None = None
    telas = []
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha.startswith("|"):
            if telas:
                break
            colunas = None
            continue
        celulas = [c.strip() for c in linha.strip("|").split("|")]
        if colunas is None:
            nomes = [c.lower() for c in celulas]
            if "tela" in nomes and any(n.startswith("texto") for n in nomes):
                colunas = ["texto" if n.startswith("texto") else n for n in nomes]
            continue
        if set("".join(celulas)) <= set(":- "):
            continue  # linha de alinhamento
        dados = dict(zip(colunas, (limpar(c) for c in celulas)))
        if dados.get("texto"):
            telas.append(dados)
    return telas


# ---------- desenho ----------

def tamanho_titulo(texto: str) -> int:
    n = len(texto)
    if n <= 40:
        return 100
    if n <= 70:
        return 86
    if n <= 100:
        return 74
    return 62


def estrelas(semente: int) -> str:
    sorteio = random.Random(semente)
    pontos = []
    for _ in range(28):
        x, y = sorteio.randint(40, LARGURA - 40), sorteio.randint(40, ALTURA - 40)
        r = sorteio.choice([1.5, 2, 2.5, 3])
        o = sorteio.choice([0.25, 0.35, 0.5, 0.7])
        pontos.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{COR["creme"]}" opacity="{o}"/>')
    return (f'<svg class="estrelas" aria-hidden="true" width="{LARGURA}" height="{ALTURA}" '
            f'viewBox="0 0 {LARGURA} {ALTURA}">{"".join(pontos)}</svg>')


def css_base() -> str:
    return f"""
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: {COR["nanquim"]}; }}
.tela {{ width: {LARGURA}px; height: {ALTURA}px; position: relative; overflow: hidden;
  color: {COR["creme"]}; font-family: {FONTE["texto"]}; }}
.estrelas {{ position: absolute; inset: 0; }}
.miolo {{ position: absolute; left: 100px; right: 100px; top: {SEGURO_TOPO}px; bottom: {SEGURO_BASE}px;
  display: flex; flex-direction: column; justify-content: center; gap: 40px; }}
.kicker {{ font-family: {FONTE["mono"]}; font-size: 30px; letter-spacing: 0.14em; text-transform: uppercase;
  color: {COR["ouro-kapton"]}; display: flex; align-items: center; gap: 20px; }}
.kicker::after {{ content: ""; flex: 1; height: 2px; background: {COR["ouro-kapton"]}; opacity: 0.35; }}
.texto {{ margin: 0; font-family: {FONTE["titulo"]}; font-weight: 700; line-height: 1.12; color: {COR["creme"]}; }}
.assinatura {{ position: absolute; left: 100px; right: 100px; bottom: {SEGURO_BASE - 120}px;
  display: flex; align-items: center; gap: 20px; font-family: {FONTE["mono"]}; font-size: 26px;
  letter-spacing: 0.14em; text-transform: uppercase; color: {COR["creme"]}; opacity: 0.85; }}
.assinatura svg {{ width: 64px; height: 64px; }}
.final .assinatura {{ bottom: auto; top: {SEGURO_TOPO}px; }}
.final .assinatura svg {{ width: 120px; height: 120px; }}
.final .miolo {{ top: {SEGURO_TOPO + 160}px; }}
"""


def monograma(prefixo: str) -> str:
    svg = MONOGRAMA
    for gid in ("casco", "visor", "visorFundo", "metal"):
        svg = svg.replace(f'id="{gid}"', f'id="{prefixo}{gid}"').replace(f"url(#{gid})", f"url(#{prefixo}{gid})")
    return svg


def html_tela(tela: dict, indice: int, total: int, selo: str) -> str:
    halo = COR[HALOS[indice % len(HALOS)]]
    final = indice == total - 1
    fundo = (f"radial-gradient(circle at {'82% 18%' if indice % 2 == 0 else '18% 82%'}, {halo}55, transparent 55%), "
             f"linear-gradient(165deg, {COR['cockpit']} 0%, {COR['nanquim']} 100%)")
    texto = tela["texto"]
    kicker = f'<div class="kicker">{html.escape(selo)}</div>' if selo else ""
    return (
        f'<div class="tela{" final" if final else ""}" style="background: {fundo}">'
        f"{estrelas(indice + 7)}"
        f'<div class="miolo">{kicker}'
        f'<p class="texto" style="font-size: {tamanho_titulo(texto)}px">{html.escape(texto)}</p>'
        f"</div>"
        f'<div class="assinatura">{monograma(f"m{indice}")}<span>{html.escape(TOKENS["empresa"]["nome"])}</span></div>'
        f"</div>"
    )


def pagina_tela(tela: dict, indice: int, total: int, selo: str) -> str:
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{GOOGLE_FONTS}"><style>{css_base()}</style></head>'
            f"<body>{html_tela(tela, indice, total, selo)}</body></html>")


def pagina_indice(titulo: str, telas: list[dict], com_png: bool, selo: str) -> str:
    escala = 0.32
    cartoes = []
    for i, tela in enumerate(telas):
        if com_png:
            imagem = f'<img src="tela-{i + 1}.png" width="{int(LARGURA * escala)}" height="{int(ALTURA * escala)}" alt="Tela {i + 1}: {html.escape(tela["texto"])}">'
        else:
            imagem = (f'<div class="moldura"><div style="transform: scale({escala}); transform-origin: 0 0">'
                      f"{html_tela(tela, i, len(telas), selo)}</div></div>")
        notas = []
        if tela.get("visual"):
            notas.append(f"<dt>Arte sugerida</dt><dd>{html.escape(tela['visual'])}</dd>")
        if tela.get("interação") or tela.get("interacao"):
            notas.append(f"<dt>Adicionar no app</dt><dd>{html.escape(tela.get('interação') or tela.get('interacao'))}</dd>")
        baixar = f'<a href="tela-{i + 1}.png" download>Baixar PNG</a>' if com_png else ""
        cartoes.append(
            f'<figure><figcaption>{i + 1} · {html.escape(tela.get("papel", ""))}</figcaption>{imagem}'
            f'<dl>{"".join(notas)}</dl>{baixar}</figure>'
        )
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<link rel="stylesheet" href="{GOOGLE_FONTS}">
<style>
{css_base()}
body {{ padding: 48px 32px; font-family: {FONTE["texto"]}; color: {COR["creme"]}; }}
h1 {{ font-family: {FONTE["titulo"]}; font-size: 40px; margin: 0 0 8px; }}
.sub {{ color: {COR["creme"]}; opacity: 0.75; margin: 0 0 32px; font-size: 18px; }}
.grade {{ display: flex; flex-wrap: wrap; gap: 32px; }}
figure {{ margin: 0; width: {int(LARGURA * escala)}px; }}
figcaption {{ font-family: {FONTE["mono"]}; font-size: 14px; letter-spacing: 0.1em; text-transform: uppercase;
  color: {COR["ouro-kapton"]}; margin-bottom: 10px; }}
figure img, .moldura {{ display: block; border-radius: 16px; overflow: hidden;
  width: {int(LARGURA * escala)}px; height: {int(ALTURA * escala)}px; }}
dl {{ font-size: 15px; line-height: 1.4; margin: 12px 0; }}
dt {{ font-weight: 600; color: {COR["ouro-kapton"]}; }}
dd {{ margin: 0 0 8px; }}
a {{ color: {COR["creme"]}; font-weight: 600; }}
</style></head>
<body>
<h1>{html.escape(titulo)}</h1>
<p class="sub">{len(telas)} telas de 1080 × 1920. {"Baixe cada PNG e poste na ordem." if com_png else "Gere os PNG rodando o script com um navegador Chromium instalado."}</p>
<div class="grade">{"".join(cartoes)}</div>
</body></html>
"""


# ---------- PNG ----------

def achar_navegador() -> str | None:
    for caminho in NAVEGADORES:
        if caminho and Path(caminho).exists():
            return caminho
    return None


def fotografar(navegador: str, html_arquivo: Path, png: Path) -> bool:
    comando = [
        navegador, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
        "--force-device-scale-factor=1", f"--window-size={LARGURA},{ALTURA}",
        "--virtual-time-budget=4000", f"--screenshot={png}", html_arquivo.as_uri(),
    ]
    resultado = subprocess.run(comando, capture_output=True, text=True, timeout=90)
    return resultado.returncode == 0 and png.exists()


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera as imagens de uma sequência de stories.")
    parser.add_argument("arquivo", help="o .md dos stories, por exemplo conteudo/exemplos/2026-12-16-saturno.md")
    parser.add_argument("--so-html", action="store_true", help="gera só o index.html, sem PNG")
    args = parser.parse_args()

    origem = Path(args.arquivo).resolve()
    texto = origem.read_text(encoding="utf-8")
    telas = ler_telas(texto)
    if not telas:
        print("Não achei a tabela de telas. Ela precisa ter as colunas 'Tela' e 'Texto' (veja conteudo/modelos/stories.md).")
        return 1

    for i, tela in enumerate(telas, 1):
        if len(tela["texto"].split()) > 15:
            print(f"Aviso: a tela {i} tem mais de 15 palavras (o guia pede no máximo 15).")

    meta = ler_frontmatter(texto)
    titulo = f"Stories: {meta.get('assunto') or origem.stem}"
    # Rótulo pequeno no alto de cada tela: o campo 'selo' do frontmatter ou, se não houver, o assunto.
    selo = meta.get("selo") or meta.get("assunto") or ""
    saida = origem.with_suffix("")
    saida.mkdir(exist_ok=True)

    navegador = None if args.so_html else achar_navegador()
    gerados = []
    if navegador:
        with tempfile.TemporaryDirectory() as tmp:
            for i, tela in enumerate(telas):
                pagina = Path(tmp) / f"tela-{i + 1}.html"
                pagina.write_text(pagina_tela(tela, i, len(telas), selo), encoding="utf-8")
                png = saida / f"tela-{i + 1}.png"
                if fotografar(navegador, pagina, png):
                    gerados.append(png)
                else:
                    print(f"Não consegui gerar {png.name}.")
    elif not args.so_html:
        print("Não achei Chrome, Edge, Brave ou Chromium. Gerei só o index.html.")
        print("Se o navegador estiver em outro lugar, rode de novo com NAVEGADOR=/caminho/do/navegador.")

    com_png = bool(gerados) and len(gerados) == len(telas)
    (saida / "index.html").write_text(pagina_indice(titulo, telas, com_png, selo), encoding="utf-8")

    rel = saida.relative_to(RAIZ) if saida.is_relative_to(RAIZ) else saida
    print(f"Pronto: {len(telas)} telas em {rel}/")
    for png in gerados:
        print(f"  - {png.name}")
    print("  - index.html (abra no navegador para ver tudo lado a lado)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
