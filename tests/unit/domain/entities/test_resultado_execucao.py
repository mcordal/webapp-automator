"""Testes para ResultadoExecucao."""

from datetime import datetime
import pytest
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.mensagem import Mensagem, TipoMensagem


class TestResultadoExecucao:
    """Testes para a Entidade ResultadoExecucao."""
    
    def test_criar_resultado_sucesso(self):
        """Deve criar um resultado de sucesso."""
        resultado = ResultadoExecucao.sucesso()
        assert resultado.foi_sucesso()
        assert not resultado.tem_mensagens()
    
    def test_criar_resultado_falha(self):
        """Deve criar um resultado de falha."""
        mensagem = Mensagem("Erro ocorreu", TipoMensagem.ERRO)
        mensagens = Mensagens([mensagem])
        resultado = ResultadoExecucao.falha(mensagens)
        assert not resultado.foi_sucesso()
        assert resultado.tem_mensagens()
    
    def test_resultado_sucesso_com_erro_levanta_excecao(self):
        """Deve levantar exceção se resultado de sucesso tiver erros."""
        mensagem = Mensagem("Erro", TipoMensagem.ERRO)
        mensagens = Mensagens([mensagem])
        with pytest.raises(ValueError, match="não pode ter mensagens de erro"):
            ResultadoExecucao(
                sucesso=True,
                mensagens=mensagens,
                timestamp=datetime.now()
            )

