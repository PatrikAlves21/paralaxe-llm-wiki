#!/usr/bin/env python3
"""Gera os ícones SVG de cada pasta do projeto a partir de marca/tokens.json.

Uso: python3 scripts/gerar_icones.py
Não edite os SVG à mão: mude este script ou os tokens e rode de novo.
Só usa a biblioteca padrão do Python.
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TOKENS = json.loads((RAIZ / "marca" / "tokens.json").read_text(encoding="utf-8"))
CORES = TOKENS["cores"]
SAIDA = RAIZ / "marca" / "icones"

# Desenhos em grade 48x48, traço simples. {c} = cor do ícone, {f} = fundo claro.
DESENHOS = {
    # Fontes: folha com canto dobrado (material bruto que chega)
    "fontes": '<path d="M14 6h14l8 8v28H14z" fill="{f}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
              '<path d="M28 6v8h8" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
              '<path d="M19 24h12M19 30h12M19 36h8" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
    # Wiki: três páginas ligadas (conhecimento organizado)
    "wiki": '<circle cx="24" cy="12" r="6" fill="{f}" stroke="{c}" stroke-width="3"/>'
            '<circle cx="11" cy="36" r="6" fill="{f}" stroke="{c}" stroke-width="3"/>'
            '<circle cx="37" cy="36" r="6" fill="{f}" stroke="{c}" stroke-width="3"/>'
            '<path d="M21 17l-7 14M27 17l7 14M17 36h14" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
    # Concorrentes: luneta apontada (observar o mercado)
    "concorrentes": '<path d="M8 30l26-14 4 8-26 14z" fill="{f}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
                    '<path d="M20 33l-6 9M22 32l6 10" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
                    '<circle cx="40" cy="10" r="2.5" fill="{c}"/>',
    # Conteúdo: balão de fala com estrela
    "conteudo": '<path d="M8 10h32v22H22l-8 7v-7H8z" fill="{f}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
                '<path d="M24 14l2 5h5l-4 3 2 5-5-3-5 3 2-5-4-3h5z" fill="{c}"/>',
    # Preview: cartão de post com a primeira linha destacada
    "preview": '<rect x="8" y="8" width="32" height="32" rx="4" fill="{f}" stroke="{c}" stroke-width="3"/>'
               '<rect x="13" y="13" width="22" height="12" rx="2" fill="{c}"/>'
               '<path d="M13 31h22M13 36h14" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
    # Stories: tela vertical com barras de progresso
    "stories": '<rect x="13" y="4" width="22" height="40" rx="4" fill="{f}" stroke="{c}" stroke-width="3"/>'
               '<path d="M17 10h4M23 10h4M29 10h2" stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>'
               '<circle cx="24" cy="26" r="5" fill="none" stroke="{c}" stroke-width="3"/>',
    # Segurança: escudo com visto
    "seguranca": '<path d="M24 5l15 6v11c0 10-6 17-15 21-9-4-15-11-15-21V11z" fill="{f}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
                 '<path d="M17 24l5 5 9-10" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
}


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    fundo = CORES["ficha"]
    for nome, desenho in DESENHOS.items():
        cor = CORES[TOKENS["icones"][nome]]
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48" '
            f'role="img" aria-label="{nome}">{desenho.format(c=cor, f=fundo)}</svg>\n'
        )
        (SAIDA / f"{nome}.svg").write_text(svg, encoding="utf-8")
        print(f"marca/icones/{nome}.svg")


if __name__ == "__main__":
    main()
