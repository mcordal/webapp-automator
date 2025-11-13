"""Testes para Validador."""

import pytest
from unittest.mock import Mock
from domain.entities.acao import Acao, TipoAcao
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.mensagem import TipoMensagem
from infrastructure.playwright.validador import Validador


class TestValidador:
    """Testes para Validador."""
    
    def test_executar_acao_verificar_mensagem_sucesso(self):
        """Deve executar ação de verificar mensagem de sucesso."""
        page_mock = Mock()
        page_mock.obter_texto = Mock(return_value="Sucesso!")
        validador = Validador(page_mock)
        
        seletor = SeletorCSS("#mensagem")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.VALIDACAO,
            seletor=seletor,
            descricao="Verificar mensagem",
            metadados={"acao": "verificar_mensagem_sucesso"}
        )
        
        mensagem = validador.executar(acao)
        assert mensagem.tipo == TipoMensagem.SUCESSO
        assert mensagem.texto == "Sucesso!"
    
    def test_executar_acao_verificar_elemento_visivel(self):
        """Deve executar ação de verificar elemento visível."""
        page_mock = Mock()
        page_mock.esta_visivel = Mock(return_value=True)
        validador = Validador(page_mock)
        
        seletor = SeletorCSS("#elemento")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.VALIDACAO,
            seletor=seletor,
            descricao="Verificar visível",
            metadados={"acao": "verificar_elemento_visivel"}
        )
        
        mensagem = validador.executar(acao)
        assert mensagem.tipo == TipoMensagem.SUCESSO
    
    def test_verificar_elemento_nao_visivel_levanta_excecao(self):
        """Deve levantar exceção se elemento não estiver visível."""
        page_mock = Mock()
        page_mock.esta_visivel = Mock(return_value=False)
        validador = Validador(page_mock)
        
        seletor = SeletorCSS("#elemento")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.VALIDACAO,
            seletor=seletor,
            descricao="Verificar visível",
            metadados={"acao": "verificar_elemento_visivel"}
        )
        
        with pytest.raises(AssertionError):
            validador.executar(acao)
    
    def test_executar_acao_nao_validacao_levanta_excecao(self):
        """Deve levantar exceção para ação que não é validação."""
        page_mock = Mock()
        validador = Validador(page_mock)
        
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=SeletorCSS("#campo"),
            descricao="Preencher"
        )
        
        with pytest.raises(TypeError, match="não é de validação"):
            validador.executar(acao)

