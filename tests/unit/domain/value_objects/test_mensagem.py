"""Testes para Mensagem."""

import pytest
from domain.value_objects.mensagem import Mensagem, TipoMensagem


class TestMensagem:
    """Testes para o Value Object Mensagem."""
    
    def test_criar_mensagem_sucesso(self):
        """Deve criar uma mensagem de sucesso."""
        mensagem = Mensagem("Operação concluída", TipoMensagem.SUCESSO)
        assert mensagem.eh_sucesso()
        assert not mensagem.eh_erro()
        assert not mensagem.eh_aviso()
    
    def test_criar_mensagem_erro(self):
        """Deve criar uma mensagem de erro."""
        mensagem = Mensagem("Erro ao processar", TipoMensagem.ERRO)
        assert mensagem.eh_erro()
        assert not mensagem.eh_sucesso()
        assert not mensagem.eh_aviso()
    
    def test_criar_mensagem_aviso(self):
        """Deve criar uma mensagem de aviso."""
        mensagem = Mensagem("Atenção necessária", TipoMensagem.AVISO)
        assert mensagem.eh_aviso()
        assert not mensagem.eh_sucesso()
        assert not mensagem.eh_erro()
    
    def test_mensagem_vazia_levanta_excecao(self):
        """Deve levantar exceção para mensagem vazia."""
        with pytest.raises(ValueError, match="não pode ser vazia"):
            Mensagem("", TipoMensagem.SUCESSO)
    
    def test_mensagem_apenas_espacos_levanta_excecao(self):
        """Deve levantar exceção para mensagem apenas com espaços."""
        with pytest.raises(ValueError, match="não pode ser vazia"):
            Mensagem("   ", TipoMensagem.ERRO)

