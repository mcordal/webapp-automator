"""Testes para Fluxo."""

import pytest
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL


class TestFluxo:
    """Testes para a Entidade Fluxo."""
    
    def _criar_fluxo_teste(self, identificador: str = "fluxo1", nome: str = "Fluxo de Teste") -> Fluxo:
        """Helper para criar fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Preencher campo"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador=identificador,
            nome=nome,
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_criar_fluxo_valido(self):
        """Deve criar um fluxo válido."""
        fluxo = self._criar_fluxo_teste()
        assert fluxo.quantidade_acoes() == 1
    
    def test_fluxo_sem_acoes_levanta_excecao(self):
        """Deve levantar exceção para fluxo sem ações."""
        acoes = Acoes([])
        url_inicial = URL("https://example.com")
        with pytest.raises(ValueError, match="pelo menos uma ação"):
            Fluxo(
                identificador="fluxo1",
                nome="Fluxo Vazio",
                descricao="Descrição",
                url_inicial=url_inicial,
                acoes=acoes
            )
    
    def test_fluxo_identificador_vazio_levanta_excecao(self):
        """Deve levantar exceção para identificador vazio."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Fluxo(
                identificador="",
                nome="Fluxo",
                descricao="Descrição",
                url_inicial=url_inicial,
                acoes=acoes
            )
    
    def test_fluxo_nome_vazio_levanta_excecao(self):
        """Deve levantar exceção para nome vazio."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Fluxo(
                identificador="fluxo1",
                nome="",
                descricao="Descrição",
                url_inicial=url_inicial,
                acoes=acoes
            )
    
    def test_fluxo_descricao_vazia_levanta_excecao(self):
        """Deve levantar exceção para descrição vazia."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        with pytest.raises(ValueError, match="não pode ser vazia"):
            Fluxo(
                identificador="fluxo1",
                nome="Fluxo",
                descricao="",
                url_inicial=url_inicial,
                acoes=acoes
            )
