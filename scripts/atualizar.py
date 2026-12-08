"""Atualiza as partes vivas do README: o que toca no servidor de rádio e o último relatório do laboratório.

Roda de hora em hora pelo GitHub Actions (.github/workflows/atualizar.yml). Só usa a biblioteca padrão.
Se uma fonte não responder, aquela parte fica como estava e o resto segue.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
README = RAIZ / "README.md"

BRASILIA = timezone(timedelta(hours=-3))  # sem horário de verão desde 2019
API_RADIO = "https://radio.techmc.com.br/api/nowplaying"
LAB = "GuiMillares/lab-soc-crowdsec"

# Rádio com site próprio ganha link no nome.
SITES = {
    "playmidia_fm": "https://playmidiafm.com.br",
    "bunka_diadema": "https://bunkadiadema.com.br",
}
# Rádios da casa, usadas para testar o servidor.
TESTE = {"radio_modelo"}


def buscar(url: str, json_: bool = True):
    cabecalhos = {"User-Agent": "perfil-GuiMillares (github.com/GuiMillares)"}
    if url.startswith("https://api.github.com/"):
        cabecalhos["Accept"] = "application/vnd.github+json"
        if os.environ.get("GITHUB_TOKEN"):
            cabecalhos["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=cabecalhos), timeout=20) as resposta:
        dados = resposta.read().decode("utf-8")
    return json.loads(dados) if json_ else dados


def celula(texto: str) -> str:
    """Texto seguro para uma célula de tabela em Markdown."""
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto.replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;")


def bloco_radio(agora: datetime) -> str:
    linhas = []
    for estacao in buscar(API_RADIO):
        dados = estacao["station"]
        if not dados.get("is_public") or not estacao.get("is_online"):
            continue
        nome = celula(dados["name"]) + (" (de teste)" if dados["shortcode"] in TESTE else "")
        site = SITES.get(dados["shortcode"])
        ao_vivo = estacao.get("live") or {}
        if ao_vivo.get("is_live"):
            tocando = f"Ao vivo com {ao_vivo.get('streamer_name') or 'o locutor'}"
        else:
            musica = (estacao.get("now_playing") or {}).get("song") or {}
            titulo, artista = musica.get("title", "").strip(), musica.get("artist", "").strip()
            tocando = f"{titulo}, de {artista}" if titulo and artista else musica.get("text") or "Sem o nome da música"
        linhas.append(
            f"| {f'[{nome}]({site})' if site else nome} | {celula(tocando)} | [Ouvir]({dados['public_player_url']}) |"
        )

    lido = f"Lido em {agora:%d/%m/%Y} às {agora:%H}h{agora:%M}, horário de Brasília."
    if not linhas:
        return f"Nenhuma rádio no ar nesta leitura. {lido}"
    return "\n".join(["| Rádio | Tocando | |", "| --- | --- | --- |", *linhas, "", lido])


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
    agora = datetime.now(BRASILIA)
    texto = README.read_text(encoding="utf-8")
    novo = texto
    for nome, gerar in (("radio", lambda: bloco_radio(agora)), ("lab", bloco_lab)):
        try:
            novo = trocar(novo, nome, gerar())
        except Exception as erro:  # uma fonte fora do ar não pode travar a outra
            print(f"{nome}: mantido como estava ({erro})", file=sys.stderr)
    if novo != texto:
        README.write_text(novo, encoding="utf-8")
        print("README atualizado.")
    else:
        print("Nada mudou.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
