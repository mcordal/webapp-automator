"""Testes para Transacao."""

import pytest
from datetime import datetime
from domain.entities.transacao import Transacao, StatusTransacao
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.seletor_css import SeletorCSS


class TestTransacao:
    """Testes para a Entidade Transacao."""
    
    def _criar_fluxo_teste(self) -> Fluxo:
        """Helper para criar um fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        from domain.value_objects.url import URL
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_criar_transacao_pendente(self):
        """Deve criar uma transação com status pendente."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={"nome": "João"}
        )
        assert transacao.status == StatusTransacao.PENDENTE
        assert not transacao.esta_concluida()
        assert not transacao.esta_falhada()
    
    def test_iniciar_transacao(self):
        """Deve marcar transação como em execução."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={}
        )
        transacao.iniciar()
        assert transacao.status == StatusTransacao.EM_EXECUCAO
        assert transacao.timestamp_inicio is not None
    
    def test_concluir_transacao_com_sucesso(self):
        """Deve marcar transação como concluída com sucesso."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={}
        )
        resultado = ResultadoExecucao.sucesso()
        transacao.concluir_com_sucesso(resultado)
        assert transacao.esta_concluida()
        assert transacao.foi_sucesso()
        assert transacao.timestamp_fim is not None
    
    def test_falhar_transacao(self):
        """Deve marcar transação como falhada."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={}
        )
        mensagens = Mensagens([])
        resultado = ResultadoExecucao.falha(mensagens)
        transacao.falhar(resultado)
        assert transacao.esta_falhada()
        assert not transacao.foi_sucesso()
        assert transacao.timestamp_fim is not None
    
    def test_transacao_identificador_vazio_levanta_excecao(self):
        """Deve levantar exceção para identificador vazio."""
        fluxo = self._criar_fluxo_teste()
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Transacao(
                identificador="",
                fluxo=fluxo,
                dados_entrada={}
            )

