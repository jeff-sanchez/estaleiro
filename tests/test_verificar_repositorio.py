"""Testes das verificações automáticas do repositório.

Escritos antes do código (TDD): cada teste descreve uma regra da GOVERNANCA.md.
"""

from pathlib import Path

import pytest

from scripts.verificar_repositorio import (
    verificar_fichas,
    verificar_fontes,
    verificar_privado,
)


def fonte(**sobrescrever):
    base = {
        "id": "scrum-guide-2020",
        "caderno": "agil-produto",
        "titulo": "Scrum Guide 2020",
        "classificacao": "Aberta",
        "licenca": "CC BY-SA 4.0",
        "url": "https://scrumguides.org/scrum-guide.html",
        "status": "pendente",
    }
    base.update(sobrescrever)
    return base


# Regra: toda fonte tem os campos obrigatórios.
def test_fonte_completa_passa():
    assert verificar_fontes({"fontes": [fonte()]}) == []


@pytest.mark.parametrize("campo", ["id", "caderno", "titulo", "classificacao", "licenca", "status"])
def test_fonte_sem_campo_obrigatorio_falha(campo):
    f = fonte()
    del f[campo]
    erros = verificar_fontes({"fontes": [f]})
    assert any(campo in e for e in erros)


# Regra: material pago (Privada) nunca entra no repositório.
def test_fonte_privada_e_bloqueada():
    erros = verificar_fontes({"fontes": [fonte(classificacao="Privada")]})
    assert any("Privada" in e for e in erros)


# Regra: só existem as etiquetas Aberta e Referência.
def test_classificacao_desconhecida_falha():
    erros = verificar_fontes({"fontes": [fonte(classificacao="Livre")]})
    assert erros


# Regra: status só pendente, aprovada ou rejeitada.
def test_status_desconhecido_falha():
    erros = verificar_fontes({"fontes": [fonte(status="talvez")]})
    assert erros


# Regra: fonte Aberta precisa de link, para conferência da licença.
def test_fonte_aberta_sem_url_falha():
    erros = verificar_fontes({"fontes": [fonte(url=None)]})
    assert any("url" in e for e in erros)


def test_fonte_referencia_sem_url_unico_passa():
    assert verificar_fontes({"fontes": [fonte(classificacao="Referência", url=None)]}) == []


# Regra: ids não se repetem.
def test_id_repetido_falha():
    erros = verificar_fontes({"fontes": [fonte(), fonte()]})
    assert any("repetido" in e for e in erros)


# Regra: FM2S foi excluída por decisão do dono do produto (30/11/2026).
@pytest.mark.parametrize("campo", ["titulo", "url", "id"])
def test_fonte_fm2s_e_bloqueada(campo):
    valor = {"titulo": "Apostila FM2S Green Belt", "url": "https://fm2s.com.br/x", "id": "fm2s-apostila"}[campo]
    erros = verificar_fontes({"fontes": [fonte(**{campo: valor})]})
    assert any("FM2S" in e for e in erros)


# Regra: nada da pasta privado/ pode ser rastreado pelo Git.
def test_arquivo_em_privado_falha():
    erros = verificar_privado(["README.md", "privado/apostila.pdf"])
    assert erros == ["Arquivo da camada privada no repositório: privado/apostila.pdf"]


def test_sem_arquivos_privados_passa():
    assert verificar_privado(["README.md", "docs/privado-explicado.md"]) == []


# Regra: toda ficha declara fonte, classificação, licença e data de revisão.
FICHA_OK = """---
titulo: RICE
fonte: frameworks-priorizacao
classificacao: Referência
licenca: Resumo próprio, CC BY-SA 4.0
revisao: 2026-12-01
---
# RICE
"""


def test_ficha_completa_passa(tmp_path: Path):
    (tmp_path / "rice.md").write_text(FICHA_OK, encoding="utf-8")
    assert verificar_fichas(tmp_path) == []


def test_ficha_sem_cabecalho_falha(tmp_path: Path):
    (tmp_path / "rice.md").write_text("# RICE\n", encoding="utf-8")
    assert verificar_fichas(tmp_path)


def test_ficha_sem_revisao_falha(tmp_path: Path):
    (tmp_path / "rice.md").write_text(FICHA_OK.replace("revisao: 2026-12-01\n", ""), encoding="utf-8")
    erros = verificar_fichas(tmp_path)
    assert any("revisao" in e for e in erros)


def test_readme_da_pasta_de_fichas_e_ignorado(tmp_path: Path):
    (tmp_path / "README.md").write_text("# Como escrever uma ficha\n", encoding="utf-8")
    assert verificar_fichas(tmp_path) == []


# Regra: toda fonte citada numa ficha precisa estar aprovada na lista.
APROVADAS = {"frameworks-priorizacao", "nygard-2011-adr"}


def test_ficha_com_fonte_aprovada_passa(tmp_path: Path):
    (tmp_path / "rice.md").write_text(FICHA_OK, encoding="utf-8")
    assert verificar_fichas(tmp_path, APROVADAS) == []


def test_ficha_com_varias_fontes_aprovadas_passa(tmp_path: Path):
    texto = FICHA_OK.replace("fonte: frameworks-priorizacao", "fonte: frameworks-priorizacao, nygard-2011-adr")
    (tmp_path / "seletor.md").write_text(texto, encoding="utf-8")
    assert verificar_fichas(tmp_path, APROVADAS) == []


def test_ficha_com_fonte_fora_da_lista_falha(tmp_path: Path):
    texto = FICHA_OK.replace("fonte: frameworks-priorizacao", "fonte: frameworks-priorizacao, livro-pago-qualquer")
    (tmp_path / "x.md").write_text(texto, encoding="utf-8")
    erros = verificar_fichas(tmp_path, APROVADAS)
    assert any("livro-pago-qualquer" in e for e in erros)
