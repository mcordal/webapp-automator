"""Testes para Navegador."""

import pytest
from unittest.mock import Mock, MagicMock
from domain.entities.acao import Acao, TipoAcao
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from infrastructure.playwright.navegador import Navegador


class TestNavegador:
    """Testes para Navegador."""
    
    def test_executar_acao_navegacao_url(self):
        """Deve executar ação de navegar para URL."""
        page_mock = Mock()
        page_mock.obter_page_nativo = Mock()
        navegador = Navegador(page_mock)
        
        url = URL("https://example.com")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.NAVEGACAO,
            seletor=SeletorCSS("body"),
            descricao="Navegar",
            url=url
        )
        
        navegador.executar(acao)
        page_mock.navegar_para.assert_called_once_with(url)
    
    def test_executar_acao_clicar(self):
        """Deve executar ação de clicar."""
        page_mock = Mock()
        navegador = Navegador(page_mock)
        
        seletor = SeletorCSS("#botao")
        url = URL("https://example.com")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.NAVEGACAO,
            seletor=seletor,
            descricao="Clicar",
            url=url,
            metadados={"acao": "clicar"}
        )
        
        navegador.executar(acao)
        page_mock.clicar_em.assert_called_once_with(seletor)
    
    def test_executar_acao_hover(self):
        """Deve executar ação de hover."""
        page_mock = Mock()
        page_nativo_mock = Mock()
        page_mock.obter_page_nativo = Mock(return_value=page_nativo_mock)
        navegador = Navegador(page_mock)
        
        seletor = SeletorCSS("#elemento")
        url = URL("https://example.com")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.NAVEGACAO,
            seletor=seletor,
            descricao="Hover",
            url=url,
            metadados={"acao": "hover"}
        )
        
        navegador.executar(acao)
        page_nativo_mock.hover.assert_called_once_with(str(seletor))
    
    def test_executar_acao_nao_navegacao_levanta_excecao(self):
        """Deve levantar exceção para ação que não é navegação."""
        page_mock = Mock()
        navegador = Navegador(page_mock)
        
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=SeletorCSS("#campo"),
            descricao="Preencher"
        )
        
        with pytest.raises(TypeError, match="não é de navegação"):
            navegador.executar(acao)

