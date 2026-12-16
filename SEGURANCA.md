<img src="marca/icones/seguranca.svg" width="40" alt="">

# Segurança: o que nunca entra aqui

Este projeto é público. Tudo que for commitado pode ser lido, copiado e indexado por buscadores, e apagar depois não resolve, porque o histórico do git guarda a versão antiga. Por isso a regra é barrar na entrada.

## Nunca entra

- Nome, @, foto, telefone ou e-mail de pessoa física: cliente, funcionário de concorrente, quem deixou avaliação.
- CPF, CNPJ, endereço residencial, placa de carro.
- Chave de API, senha, token, arquivo `.env`.
- Print de tela inteiro (costuma carregar notificação, nome de contato e horário). Transcreva só o que importa.
- Preço negociado com cliente, contrato, nota fiscal.
- Caminho do seu computador (por exemplo, a pasta do seu usuário).

## Pode entrar

- Informação que a própria empresa concorrente publica para todo mundo: preço de tabela, roteiro, política de cancelamento.
- Avaliações **resumidas** ("três avaliações elogiam o guia"), sem nome de quem escreveu.
- Exemplos de contato com o domínio reservado `exemplo.invalid`, que não existe de verdade.

## O caminho do dado real

```text
privado/  (fica no seu computador)
   ↓  a IA ou você reescreve sem dados pessoais
fontes/   (público)
   ↓  ingestão
wiki/     (público)
```

## Antes do primeiro push

1. **Seu e-mail no git.** Cada commit grava o e-mail de quem fez. Use o e-mail anônimo que o GitHub oferece em *Settings → Emails → Keep my email addresses private* e configure só neste projeto:
   ```sh
   git config user.email "<seu-id>+<seu-usuario>@users.noreply.github.com"
   ```
2. Rode `python3 scripts/verificar.py` e só siga se ele disser que está tudo certo.
3. Rode `git status` e leia a lista de arquivos. Se aparecer algo de `privado/`, pare.

## Se algo vazou

Troque a senha ou chave na hora (isso vem antes de qualquer limpeza). Depois remova do histórico com `git filter-repo` ou peça ajuda, e considere o dado como público para sempre.
