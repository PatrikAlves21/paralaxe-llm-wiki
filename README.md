<p align="center"><img src="marca/logo/monograma.svg" width="96" alt="Monograma da Paralaxe"></p>

# Paralaxe LLM Wiki

Um exemplo pequeno e completo de **LLM Wiki**: uma pasta de textos que a inteligência artificial lê, organiza e mantém atualizada para você. Aqui ela cuida do que uma empresa sabe sobre os concorrentes e usa isso para escrever posts e stories que soam como gente.

> **A empresa é fictícia.** A Paralaxe deste projeto é uma empresa inventada de astroturismo (passeios guiados para ver estrelas) na Serra da Lamparina, uma região que também não existe. Concorrentes, preços e avaliações foram criados para a demonstração. Qualquer semelhança com empresas reais é coincidência.

## A ideia em uma cena

Pense em uma estagiária muito organizada. Toda vez que você entrega a ela um print do Instagram de um concorrente, ela lê, anota o que importa no caderno certo, risca o que ficou velho e escreve na última página o que mudou. Quando você pergunta "quanto a concorrência cobra num passeio de sábado?", ela não precisa reler todos os prints, porque o caderno já está em dia.

A LLM Wiki é esse caderno. A IA faz o papel da estagiária, e o caderno é um conjunto de arquivos de texto simples (Markdown) que qualquer pessoa consegue abrir.

## As três camadas

```text
fontes/   →   wiki/   →   conteudo/
o que chegou   o que a IA     o que a empresa
(bruto)        organizou      publica
```

`fontes/` guarda o material bruto como chegou: anotações de um print, o texto do site de um concorrente, um resumo de avaliações. Ninguém edita depois de salvo.

`wiki/` é o caderno da IA. Uma página por concorrente, uma por tema (preço, política de nuvem, jeito de falar), um quadro comparativo e um índice. Toda frase aponta de qual fonte veio.

`conteudo/` traz os guias para escrever o **preview** (as primeiras linhas e a capa de um post, aquilo que aparece antes do "ver mais") e os **stories**, com um banco de frases e exemplos prontos.

As regras que a IA segue estão em [AGENTS.md](AGENTS.md). É o único arquivo que "programa" o comportamento dela.

## Como usar (sem saber programar)

Abra esta pasta em uma ferramenta de IA que lê arquivos, como o Claude Code, o Cursor ou o Codex. Depois é conversa:

1. **Ensinar algo novo.** Cole o material em um arquivo dentro de `fontes/` (há um modelo em [modelos/fonte.md](modelos/fonte.md)) e diga: *"ingere a fonte nova"*. A IA atualiza as páginas da wiki e anota tudo em [wiki/log.md](wiki/log.md).
2. **Perguntar.** *"Quem tem o passeio mais barato para casal?"* ou *"Alguém reembolsa quando fica nublado?"*. A resposta vem com o link da página de onde saiu.
3. **Criar conteúdo.** *"Faz um preview e 4 stories sobre a chuva de meteoros de dezembro."* A IA consulta a wiki para não copiar a concorrência, segue o [guia de stories](conteudo/guia-stories.md) e gera as imagens prontas para postar com `scripts/gerar_stories.py`.
4. **Fazer faxina.** *"Revisa a wiki."* A IA procura informação contraditória, página sem fonte e preço desatualizado.

## Mapa do projeto

| Ícone | Pasta | Para que serve |
| :---: | :--- | :--- |
| <img src="marca/icones/fontes.svg" width="28" alt=""> | [fontes/](fontes/README.md) | Material bruto, já limpo de dados pessoais |
| <img src="marca/icones/wiki.svg" width="28" alt=""> | [wiki/](wiki/index.md) | O caderno que a IA mantém |
| <img src="marca/icones/concorrentes.svg" width="28" alt=""> | [wiki/concorrentes/](wiki/comparativos/quadro-geral.md) | Uma página por concorrente |
| <img src="marca/icones/conteudo.svg" width="28" alt=""> | [conteudo/](conteudo/README.md) | Guias, frases e exemplos de posts |
| <img src="marca/icones/preview.svg" width="28" alt=""> | [conteudo/guia-preview.md](conteudo/guia-preview.md) | Como escrever a capa e as primeiras linhas |
| <img src="marca/icones/stories.svg" width="28" alt=""> | [conteudo/guia-stories.md](conteudo/guia-stories.md) | Como montar uma sequência de stories |
| <img src="marca/icones/seguranca.svg" width="28" alt=""> | [SEGURANCA.md](SEGURANCA.md) | O que nunca pode entrar aqui |

A identidade visual (cores, fontes, logo e ícones) fica em [marca/](marca/README.md).

## Antes de publicar qualquer mudança

```sh
python3 scripts/verificar.py
```

O script procura e-mail, telefone, CPF, chave de API e caminho do seu computador, e confere se a wiki tem link quebrado ou página sem fonte. O GitHub roda o mesmo teste a cada push.

## Usar com outra empresa

A estrutura foi feita para ser copiada. O passo a passo está em [REUSAR.md](REUSAR.md): troca-se a marca, apaga-se o conteúdo de exemplo e o resto continua funcionando.

## Licença

Livre, sob a [licença MIT](LICENSE). Pode baixar, usar, modificar, fazer fork e usar em projeto comercial. O único pedido da licença é manter o aviso de copyright nas cópias. Num fork para outra empresa, troque o nome e o logo da Paralaxe pelos seus (veja [REUSAR.md](REUSAR.md)).
