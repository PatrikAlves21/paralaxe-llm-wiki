#!/usr/bin/env python3
"""Confere o projeto antes de qualquer commit ou push.

Faz duas coisas:
1. Vazamento: procura e-mail, telefone, CPF, CNPJ, chaves de API e caminhos
   do seu computador em todos os arquivos versionáveis.
2. Saúde da wiki: links quebrados, página sem frontmatter, página da wiki
   sem fonte e página fora do index.md.

Uso: python3 scripts/verificar.py
Sai com código 1 se achar problema (o CI usa isso para barrar o push).
Só usa a biblioteca padrão do Python.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
IGNORAR_PASTAS = {".git", "privado", "node_modules", ".venv", "__pycache__"}
EXTENSOES = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".csv", ".svg", ".html"}

# Padrões de vazamento. Exemplos fictícios usam o domínio reservado exemplo.invalid.
VAZAMENTOS = {
    "e-mail": re.compile(r"[\w.+-]+@(?!exemplo\.invalid)[\w-]+\.[\w.]+"),
    "telefone": re.compile(r"\(?\b\d{2}\)?\s?9?\d{4}[-\s]\d{4}\b"),
    "CPF": re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),
    "CNPJ": re.compile(r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"),
    "chave de API": re.compile(r"\b(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[bp]-[A-Za-z0-9-]{10,})"),
    "caminho do computador": re.compile(r"(/Users/[A-Za-z]|/home/[a-z]|C:\\\\Users\\\\)"),
}
# Linhas com este marcador são ignoradas na busca de vazamento (use com parcimônia).
MARCADOR_OK = "verificar:ok"

LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")


def arquivos():
    for p in RAIZ.rglob("*"):
        if p.is_file() and p.suffix in EXTENSOES and not (set(p.relative_to(RAIZ).parts) & IGNORAR_PASTAS):
            yield p


def checar_vazamento(p, texto, erros):
    for n, linha in enumerate(texto.splitlines(), 1):
        if MARCADOR_OK in linha:
            continue
        for nome, padrao in VAZAMENTOS.items():
            if padrao.search(linha):
                erros.append(f"{p.relative_to(RAIZ)}:{n}: possível {nome}")


def checar_links(p, texto, erros):
    for alvo in LINK.findall(texto):
        if alvo.startswith(("http://", "https://", "mailto:")):
            continue
        if not (p.parent / alvo).resolve().exists():
            erros.append(f"{p.relative_to(RAIZ)}: link quebrado -> {alvo}")


def checar_wiki(erros):
    wiki = RAIZ / "wiki"
    index = (wiki / "index.md").read_text(encoding="utf-8")
    for p in wiki.rglob("*.md"):
        rel = p.relative_to(wiki).as_posix()
        if rel in {"index.md", "log.md"}:
            continue
        texto = p.read_text(encoding="utf-8")
        if not texto.startswith("---\n"):
            erros.append(f"wiki/{rel}: sem frontmatter")
        if "fontes:" not in texto.split("\n---", 1)[0]:
            erros.append(f"wiki/{rel}: frontmatter sem 'fontes:' (toda afirmação precisa de origem)")
        if f"({rel})" not in index:
            erros.append(f"wiki/{rel}: não aparece no wiki/index.md")


def main() -> int:
    erros = []
    for p in arquivos():
        texto = p.read_text(encoding="utf-8", errors="ignore")
        if p.name != "verificar.py":
            checar_vazamento(p, texto, erros)
        if p.suffix == ".md":
            checar_links(p, texto, erros)
    checar_wiki(erros)
    if erros:
        print("Encontrei problemas:\n" + "\n".join(f"  - {e}" for e in erros))
        return 1
    print("Tudo certo: nenhum vazamento aparente e a wiki está consistente.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
