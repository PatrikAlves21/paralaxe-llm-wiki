# Como reusar a estrutura com outra empresa

A Paralaxe é só o recheio. A estrutura (fontes → wiki → conteúdo, as regras em `AGENTS.md` e os scripts) serve para uma padaria, uma ótica ou um estúdio de tatuagem do mesmo jeito.

## O que é estrutura e o que é exemplo

| Fica igual | Você troca |
| :--- | :--- |
| `AGENTS.md` (só ajuste o nome e o ramo na primeira linha) | `marca/tokens.json`, `marca/voz.md`, `marca/logo/` |
| `SEGURANCA.md`, `.gitignore`, `privado/LEIA.md` | `wiki/empresa/paralaxe.md` |
| `modelos/`, `conteudo/modelos/` | `fontes/*` (menos o README) |
| `conteudo/guia-preview.md`, `conteudo/guia-stories.md` | `wiki/concorrentes/`, `wiki/temas/`, `wiki/comparativos/`, `wiki/publico/` |
| `scripts/`, `.github/` | `conteudo/banco-de-frases.md`, `conteudo/exemplos/` |

## Passo a passo

1. Copie a pasta (ou use o botão *Use this template* no GitHub).
2. Edite `marca/tokens.json`: nome, ramo, slogan e cores. Rode `python3 scripts/gerar_icones.py` para os ícones ganharem as cores novas.
3. Troque os SVG de `marca/logo/` pelo seu logo.
4. Apague o conteúdo de exemplo: os arquivos de `fontes/` (menos `README.md`), tudo de `wiki/` menos `index.md` e `log.md`, e os arquivos de `conteudo/exemplos/`. Zere o `wiki/index.md` deixando só os títulos das seções.
5. Escreva `wiki/empresa/<sua-empresa>.md` a partir de `modelos/concorrente.md`. É a mesma ficha, só que sobre você.
6. Reescreva `marca/voz.md` e `conteudo/banco-de-frases.md` com o jeito de falar da sua marca.
7. Coloque a primeira fonte em `fontes/` e peça para a IA ingerir.
8. Rode `python3 scripts/verificar.py`.

## Ramos que encaixam bem

Funciona melhor quando os concorrentes publicam preço e regras abertamente e quando o conteúdo de redes depende de momento (estação, data, clima): passeio turístico, escola de idiomas, academia, buffet, pet shop, barbearia.
