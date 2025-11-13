"""Testes para Preenchedor."""

import pytest
from unittest.mock import Mock
from domain.entities.acao import Acao, TipoAcao
from domain.value_objects.seletor_css import SeletorCSS
from infrastructure.playwright.preenchedor import Preenchedor


class TestPreenchedor:
    """Testes para Preenchedor."""
    
    def test_executar_acao_preencher(self):
        """Deve executar ação de preencher."""
        page_mock = Mock()
        preenchedor = Preenchedor(page_mock)
        
        seletor = SeletorCSS("#campo")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Preencher",
            variavel="nome"
        )
        
        valores = {"nome": "João"}
        preenchedor.executar(acao, valores)
        page_mock.preencher.assert_called_once_with(seletor, "João")
    
    def test_executar_acao_selecionar(self):
        """Deve executar ação de selecionar."""
        page_mock = Mock()
        page_nativo_mock = Mock()
        page_mock.obter_page_nativo = Mock(return_value=page_nativo_mock)
        preenchedor = Preenchedor(page_mock)
        
        seletor = SeletorCSS("#select")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Selecionar",
            variavel="opcao",
            metadados={"acao": "selecionar"}
        )
        
        valores = {"opcao": "valor1"}
        preenchedor.executar(acao, valores)
        page_nativo_mock.select_option.assert_called_once_with(str(seletor), "valor1")
    
    def test_executar_acao_nao_entrada_levanta_excecao(self):
        """Deve levantar exceção para ação que não é entrada."""
        page_mock = Mock()
        preenchedor = Preenchedor(page_mock)
        
        from domain.value_objects.url import URL
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.NAVEGACAO,
            seletor=SeletorCSS("#botao"),
            descricao="Clicar",
            url=URL("https://example.com")
        )
        
        with pytest.raises(TypeError, match="não é de entrada"):
            preenchedor.executar(acao, {})

