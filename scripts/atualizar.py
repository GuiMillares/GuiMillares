"""Atualiza a parte viva do README: o relatório mais recente do laboratório de SOC.

Roda uma vez por dia pelo GitHub Actions (.github/workflows/atualizar.yml). Só usa a biblioteca padrão.
Se o GitHub não responder, o README fica como estava.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
README = RAIZ / "README.md"
LAB = "GuiMillares/lab-soc-crowdsec"


def buscar(url: str, json_: bool = True):
    cabecalhos = {"User-Agent": "perfil-GuiMillares (github.com/GuiMillares)"}
    if url.startswith("https://api.github.com/"):
        cabecalhos["Accept"] = "application/vnd.github+json"
        if os.environ.get("GITHUB_TOKEN"):
            cabecalhos["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=cabecalhos), timeout=20) as resposta:
        dados = resposta.read().decode("utf-8")
    return json.loads(dados) if json_ else dados


def bloco_lab() -> str:
    commits = buscar(f"https://api.github.com/repos/{LAB}/commits?path=relatorios&per_page=1")
    commit = buscar(commits[0]["url"])
    relatorios = [
        f["filename"]
        for f in commit.get("files", [])
        if f["filename"].startswith("relatorios/") and f["filename"].endswith(".md") and f["status"] != "removed"
    ]
    if not relatorios:
        raise RuntimeError("o último commit da pasta relatorios não tem relatório")
    caminho = relatorios[0]
    texto = buscar(f"https://raw.githubusercontent.com/{LAB}/HEAD/{urllib.parse.quote(caminho)}", json_=False)

    titulo = next((l[2:].strip() for l in texto.splitlines() if l.startswith("# ")), caminho)
    paragrafos = [p.strip() for p in texto.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", "|", "-", ">"))]
    resumo = ""
    if paragrafos:
        sem_links = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", paragrafos[0].replace("\n", " "))
        resumo = re.split(r"(?<=\.)\s", sem_links, maxsplit=1)[0]

    endereco = f"https://github.com/{LAB}/blob/HEAD/{urllib.parse.quote(caminho)}"
    linhas = [f"Relatório mais recente: [{titulo}]({endereco})"]
    if resumo:
        linhas += ["", f"> {resumo}"]
    return "\n".join(linhas)


def trocar(texto: str, nome: str, conteudo: str) -> str:
    padrao = re.compile(rf"(<!-- {nome}:inicio -->).*?(<!-- {nome}:fim -->)", re.S)
    if not padrao.search(texto):
        raise RuntimeError(f"marcadores de {nome} não encontrados no README")
    return padrao.sub(lambda m: f"{m.group(1)}\n{conteudo}\n{m.group(2)}", texto)


def main() -> int:
    texto = README.read_text(encoding="utf-8")
    try:
        novo = trocar(texto, "lab", bloco_lab())
    except Exception as erro:
        print(f"lab: mantido como estava ({erro})", file=sys.stderr)
        return 0
    if novo != texto:
        README.write_text(novo, encoding="utf-8")
        print("README atualizado.")
    else:
        print("Nada mudou.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
