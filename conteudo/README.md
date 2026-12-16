<img src="../marca/icones/conteudo.svg" width="40" alt="">

# Conteúdo

Aqui a wiki vira post. A IA lê os guias, consulta a wiki e escreve.

| Arquivo | Para que serve |
| :--- | :--- |
| [guia-preview.md](guia-preview.md) | Capa e primeiras linhas de um post (o que aparece antes do "ver mais") |
| [guia-stories.md](guia-stories.md) | Sequência de 3 a 5 stories |
| [banco-de-frases.md](banco-de-frases.md) | Frases prontas por situação e trocas de frase de IA por frase de gente |
| [modelos/preview.md](modelos/preview.md) | Esqueleto para preencher |
| [modelos/stories.md](modelos/stories.md) | Esqueleto para preencher |
| [exemplos/](exemplos/2026-12-14-geminideas.md) | Peças prontas, uma por arquivo. Stories ganham uma pasta com o mesmo nome, com as imagens |

## Imagens dos stories

```sh
python3 scripts/gerar_stories.py conteudo/exemplos/2026-12-16-saturno.md
```

Gera um PNG por tela (1080 × 1920, pronto para o Instagram) e um `index.html` para ver a sequência inteira, com a arte sugerida e o que adicionar no aplicativo (link, enquete). Precisa de Python 3 e de um navegador Chrome, Edge, Brave ou Chromium. Funciona em qualquer ferramenta de IA, porque é só um comando.

## Pedido típico

> "Faz um preview e 4 stories para vender as saídas da semana que vem. Usa a wiki."

A IA vai abrir `wiki/empresa/paralaxe.md`, `wiki/temas/tom-de-voz-do-mercado.md` e o tema que tiver a ver com o pedido, e salvar o resultado em `exemplos/` com a lista das páginas que usou.
