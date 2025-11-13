"""Testes para Aguardador."""

import pytest
from unittest.mock import Mock
from domain.entities.acao import Acao, TipoAcao
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.timeout import Timeout
from infrastructure.playwright.aguardador import Aguardador


class TestAguardador:
    """Testes para Aguardador."""
    
    def test_executar_acao_aguardar_elemento(self):
        """Deve executar ação de aguardar elemento."""
        page_mock = Mock()
        aguardador = Aguardador(page_mock)
        
        seletor = SeletorCSS("#elemento")
        timeout = Timeout(5000)
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.AGUARDAR,
            seletor=seletor,
            descricao="Aguardar",
            timeout=timeout
        )
        
        aguardador.executar(acao)
        page_mock.aguardar_seletor.assert_called_once()
    
    def test_executar_acao_aguardar_ajax(self):
        """Deve executar ação de aguardar AJAX."""
        page_mock = Mock()
        page_nativo_mock = Mock()
        page_mock.obter_page_nativo = Mock(return_value=page_nativo_mock)
        aguardador = Aguardador(page_mock)
        
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.AGUARDAR,
            seletor=SeletorCSS("body"),
            descricao="Aguardar AJAX",
            metadados={"acao": "aguardar_ajax"}
        )
        
        aguardador.executar(acao)
        page_nativo_mock.wait_for_load_state.assert_called_once_with('networkidle')
    
    def test_executar_acao_nao_aguardar_levanta_excecao(self):
        """Deve levantar exceção para ação que não é aguardar."""
        page_mock = Mock()
        aguardador = Aguardador(page_mock)
        
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=SeletorCSS("#campo"),
            descricao="Preencher"
        )
        
        with pytest.raises(TypeError, match="não é de espera"):
            aguardador.executar(acao)

