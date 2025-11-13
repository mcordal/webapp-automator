"""Testes para Transacoes."""

from domain.collections.transacoes import Transacoes
from domain.entities.transacao import Transacao, StatusTransacao
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.seletor_css import SeletorCSS


class TestTransacoes:
    """Testes para a Collection Transacoes."""
    
    def _criar_fluxo(self) -> Fluxo:
        """Helper para criar fluxo de teste."""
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
    
    def _criar_transacao(self, identificador: str, sucesso: bool = True) -> Transacao:
        """Helper para criar transação de teste."""
        fluxo = self._criar_fluxo()
        transacao = Transacao(
            identificador=identificador,
            fluxo=fluxo,
            dados_entrada={}
        )
        if sucesso:
            resultado = ResultadoExecucao.sucesso()
            transacao.concluir_com_sucesso(resultado)
        else:
            mensagens = Mensagens([])
            resultado = ResultadoExecucao.falha(mensagens)
            transacao.falhar(resultado)
        return transacao
    
    def test_criar_transacoes_vazias(self):
        """Deve criar uma coleção vazia de transações."""
        transacoes = Transacoes([])
        assert transacoes.quantidade() == 0
    
    def test_filtrar_transacoes_bem_sucedidas(self):
        """Deve filtrar apenas transações bem-sucedidas."""
        trans1 = self._criar_transacao("trans1", sucesso=True)
        trans2 = self._criar_transacao("trans2", sucesso=False)
        trans3 = self._criar_transacao("trans3", sucesso=True)
        transacoes = Transacoes([trans1, trans2, trans3])
        bem_sucedidas = transacoes.bem_sucedidas()
        assert bem_sucedidas.quantidade() == 2
    
    def test_filtrar_transacoes_falhadas(self):
        """Deve filtrar apenas transações falhadas."""
        trans1 = self._criar_transacao("trans1", sucesso=True)
        trans2 = self._criar_transacao("trans2", sucesso=False)
        trans3 = self._criar_transacao("trans3", sucesso=False)
        transacoes = Transacoes([trans1, trans2, trans3])
        falhadas = transacoes.falhadas()
        assert falhadas.quantidade() == 2
    
    def test_calcular_taxa_sucesso(self):
        """Deve calcular a taxa de sucesso corretamente."""
        trans1 = self._criar_transacao("trans1", sucesso=True)
        trans2 = self._criar_transacao("trans2", sucesso=True)
        trans3 = self._criar_transacao("trans3", sucesso=False)
        transacoes = Transacoes([trans1, trans2, trans3])
        assert transacoes.taxa_sucesso() == 2/3
    
    def test_taxa_sucesso_vazia_retorna_zero(self):
        """Deve retornar zero para coleção vazia."""
        transacoes = Transacoes([])
        assert transacoes.taxa_sucesso() == 0.0
    
    def test_buscar_transacao_por_identificador(self):
        """Deve buscar uma transação pelo identificador."""
        trans1 = self._criar_transacao("trans1")
        trans2 = self._criar_transacao("trans2")
        transacoes = Transacoes([trans1, trans2])
        encontrada = transacoes.buscar_por_identificador("trans1")
        assert encontrada is not None
        assert encontrada.identificador == "trans1"

