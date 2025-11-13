"""Testes para Mensagens."""

from domain.collections.mensagens import Mensagens
from domain.value_objects.mensagem import Mensagem, TipoMensagem


class TestMensagens:
    """Testes para a Collection Mensagens."""
    
    def test_criar_mensagens_vazias(self):
        """Deve criar uma coleção vazia de mensagens."""
        mensagens = Mensagens([])
        assert mensagens.quantidade() == 0
    
    def test_filtrar_mensagens_de_erro(self):
        """Deve filtrar apenas mensagens de erro."""
        msg1 = Mensagem("Erro 1", TipoMensagem.ERRO)
        msg2 = Mensagem("Sucesso", TipoMensagem.SUCESSO)
        msg3 = Mensagem("Erro 2", TipoMensagem.ERRO)
        mensagens = Mensagens([msg1, msg2, msg3])
        erros = mensagens.mensagens_de_erro()
        assert erros.quantidade() == 2
    
    def test_filtrar_mensagens_de_sucesso(self):
        """Deve filtrar apenas mensagens de sucesso."""
        msg1 = Mensagem("Sucesso 1", TipoMensagem.SUCESSO)
        msg2 = Mensagem("Erro", TipoMensagem.ERRO)
        msg3 = Mensagem("Sucesso 2", TipoMensagem.SUCESSO)
        mensagens = Mensagens([msg1, msg2, msg3])
        sucessos = mensagens.mensagens_de_sucesso()
        assert sucessos.quantidade() == 2
    
    def test_verificar_tem_erros(self):
        """Deve verificar se há mensagens de erro."""
        msg1 = Mensagem("Erro", TipoMensagem.ERRO)
        msg2 = Mensagem("Sucesso", TipoMensagem.SUCESSO)
        mensagens = Mensagens([msg1, msg2])
        assert mensagens.tem_erros()
    
    def test_verificar_tem_sucessos(self):
        """Deve verificar se há mensagens de sucesso."""
        msg1 = Mensagem("Sucesso", TipoMensagem.SUCESSO)
        msg2 = Mensagem("Aviso", TipoMensagem.AVISO)
        mensagens = Mensagens([msg1, msg2])
        assert mensagens.tem_sucessos()

