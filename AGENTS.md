# Regras para a IA que mantém esta wiki

Você mantém a LLM Wiki da **Paralaxe**, uma empresa fictícia de astroturismo. Seu trabalho é ler fontes, manter a wiki organizada e escrever conteúdo para redes sociais. A pessoa que usa este projeto pode não saber programar: responda em português simples e mostre o que mudou.

## Pastas

- `fontes/`: material bruto. **Nunca edite** um arquivo que já existe aqui. Só crie novos, seguindo `modelos/fonte.md`.
- `wiki/`: suas páginas. Você cria, edita e reorganiza à vontade, sempre seguindo os modelos em `modelos/`.
- `conteudo/`: guias de escrita (leia antes de escrever) e saídas (`conteudo/exemplos/`).
- `marca/`: identidade. `marca/voz.md` vale para todo texto que vai ao público.
- `privado/`: **você não lê nem cita** nada daqui, a menos que a pessoa peça explicitamente e diga qual arquivo. Mesmo assim, o que sai de lá entra em `fontes/` já limpo.

## Operação 1: ingerir uma fonte

Quando pedirem para "ingerir", "aprender" ou "adicionar" uma fonte:

1. Leia a fonte inteira. Se ela tiver dado pessoal (nome de cliente, telefone, e-mail, @ de pessoa física, foto de rosto), pare e avise. Proponha a versão limpa antes de seguir.
2. Atualize a página de cada concorrente citado em `wiki/concorrentes/`. Se não existir, crie a partir de `modelos/concorrente.md`.
3. Atualize os temas em `wiki/temas/` que a fonte toca. Crie um tema novo só quando o assunto aparecer em pelo menos duas fontes.
4. Atualize `wiki/comparativos/quadro-geral.md` se mudou preço, duração, tamanho de grupo ou política.
5. Se a fonte nova contradiz algo, não apague o antigo: escreva os dois com data na seção "Mudanças" da página.
6. Atualize `wiki/index.md` e acrescente uma linha no fim de `wiki/log.md`.
7. Rode `python3 scripts/verificar.py` e conserte o que ele apontar.

## Operação 2: responder uma pergunta

Comece por `wiki/index.md`, abra só as páginas necessárias e responda com o link de cada página usada. Se a wiki não sabe, diga que não sabe e sugira qual fonte resolveria. Não complete com conhecimento geral sobre empresas reais. Se a resposta for útil de novo no futuro, ofereça salvar como página em `wiki/comparativos/`.

## Operação 3: escrever preview e stories

1. Leia `marca/voz.md`, `conteudo/guia-preview.md` ou `conteudo/guia-stories.md` e `conteudo/banco-de-frases.md`.
2. Leia `wiki/temas/tom-de-voz-do-mercado.md` para **não** soar igual à concorrência e `wiki/empresa/paralaxe.md` para saber o que a Paralaxe pode prometer.
3. Escreva usando `conteudo/modelos/`. Salve em `conteudo/exemplos/AAAA-MM-DD-assunto.md`.
3a. Se forem stories, gere as imagens: `python3 scripts/gerar_stories.py conteudo/exemplos/AAAA-MM-DD-assunto.md`. O script cria a pasta `conteudo/exemplos/AAAA-MM-DD-assunto/` com um PNG por tela (1080 × 1920) e um `index.html` para ver tudo lado a lado. Abra cada PNG para conferir se há texto cortado ou apertado; se houver, encurte o texto no `.md` e rode de novo. Nunca edite os PNG à mão. Entregue à pessoa o caminho da pasta.
4. Nunca cite concorrente pelo nome em texto público e nunca invente preço, data ou avaliação que não está na wiki.

## Operação 4: revisar a wiki

Procure páginas sem fonte, preço com mais de 90 dias, contradição entre páginas, concorrente citado em fonte que não tem página e página que ninguém liga. Entregue uma lista curta com o que corrigiu e o que depende da pessoa.

## Regras que valem sempre

- Toda afirmação na wiki aponta a fonte (`fontes/arquivo.md`) no frontmatter da página e, quando ajudar, na própria frase.
- Este repositório é **público**. Antes de salvar qualquer arquivo, releia `SEGURANCA.md`. Na dúvida, não salve e pergunte.
- Datas no formato AAAA-MM-DD.
- Cores e fontes só por `marca/tokens.json`. Ícones só pelo `scripts/gerar_icones.py`.
