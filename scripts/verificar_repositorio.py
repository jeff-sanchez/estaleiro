"""Verificações automáticas das regras da GOVERNANCA.md.

Uso: python -m scripts.verificar_repositorio
Sai com código 1 se alguma regra for violada.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CAMPOS_FONTE = ("id", "caderno", "titulo", "classificacao", "licenca", "status")
CLASSIFICACOES = {"Aberta", "Referência"}
STATUS = {"pendente", "aprovada", "rejeitada"}
CAMPOS_FICHA = ("titulo", "fonte", "classificacao", "licenca", "revisao")
FONTES_EXCLUIDAS = ("fm2s",)  # decisão do dono do produto, 30/11/2026


def verificar_fontes(dados: dict) -> list[str]:
    erros: list[str] = []
    vistos: set[str] = set()
    for i, f in enumerate(dados.get("fontes") or []):
        rotulo = f.get("id", f"#{i + 1}")
        for campo in CAMPOS_FONTE:
            if not f.get(campo):
                erros.append(f"Fonte {rotulo}: campo obrigatório ausente: {campo}")
        classe = f.get("classificacao")
        if classe == "Privada":
            erros.append(f"Fonte {rotulo}: classificação Privada não pode entrar no repositório")
        elif classe and classe not in CLASSIFICACOES:
            erros.append(f"Fonte {rotulo}: classificação desconhecida: {classe}")
        if f.get("status") and f["status"] not in STATUS:
            erros.append(f"Fonte {rotulo}: status desconhecido: {f['status']}")
        if classe == "Aberta" and not f.get("url"):
            erros.append(f"Fonte {rotulo}: fonte Aberta precisa de url")
        texto = " ".join(str(f.get(c, "")) for c in ("id", "titulo", "url")).lower()
        if any(excluida in texto for excluida in FONTES_EXCLUIDAS):
            erros.append(f"Fonte {rotulo}: conteúdo FM2S excluído por decisão do dono do produto")
        if f.get("id") in vistos:
            erros.append(f"Fonte {rotulo}: id repetido")
        vistos.add(f.get("id"))
    return erros


def verificar_privado(arquivos_rastreados: list[str]) -> list[str]:
    return [
        f"Arquivo da camada privada no repositório: {a}"
        for a in arquivos_rastreados
        if a == "privado" or a.startswith("privado/")
    ]


def _cabecalho(texto: str) -> dict | None:
    if not texto.startswith("---\n"):
        return None
    fim = texto.find("\n---", 4)
    if fim == -1:
        return None
    return yaml.safe_load(texto[4:fim]) or {}


def verificar_fichas(pasta: Path, fontes_aprovadas: set[str] | None = None) -> list[str]:
    """Confere o cabeçalho de cada ficha.

    Se `fontes_aprovadas` for informado, cada id do campo `fonte`
    (separados por vírgula) precisa estar nesse conjunto.
    """
    erros: list[str] = []
    for ficha in sorted(pasta.glob("*.md")):
        if ficha.name.lower() == "readme.md":
            continue
        cab = _cabecalho(ficha.read_text(encoding="utf-8"))
        if cab is None:
            erros.append(f"Ficha {ficha.name}: sem cabeçalho de metadados")
            continue
        for campo in CAMPOS_FICHA:
            if not cab.get(campo):
                erros.append(f"Ficha {ficha.name}: campo obrigatório ausente: {campo}")
        if fontes_aprovadas is not None and cab.get("fonte"):
            for fonte_id in (f.strip() for f in str(cab["fonte"]).split(",")):
                if fonte_id and fonte_id not in fontes_aprovadas:
                    erros.append(f"Ficha {ficha.name}: fonte fora da lista aprovada: {fonte_id}")
    return erros


def _arquivos_rastreados() -> list[str]:
    saida = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, text=True, check=True)
    return saida.stdout.splitlines()


def main() -> int:
    dados = yaml.safe_load((RAIZ / "conhecimento" / "fontes-aprovadas.yml").read_text(encoding="utf-8"))
    aprovadas = {f["id"] for f in (dados.get("fontes") or []) if f.get("status") == "aprovada"}
    erros = (
        verificar_fontes(dados)
        + verificar_privado(_arquivos_rastreados())
        + verificar_fichas(RAIZ / "conhecimento" / "fichas", aprovadas)
    )
    for e in erros:
        print(f"ERRO: {e}")
    if not erros:
        print(f"OK: {len(dados.get('fontes') or [])} fontes e fichas conferidas, nada da camada privada rastreado.")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
