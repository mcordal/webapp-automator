"""Testes para ListarTransacoesUseCase."""

from unittest.mock import Mock
from application.casos_uso.listar_transacoes import ListarTransacoesUseCase
from domain.entities.transacao import Transacao, StatusTransacao
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.collections.transacoes import Transacoes


class TestListarTransacoesUseCase:
    """Testes para ListarTransacoesUseCase."""
    
    def _criar_fluxo_teste(self) -> Fluxo:
        """Helper para criar fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_listar_transacoes_vazias(self):
        """Deve listar transações vazias."""
        repositorio_mock = Mock()
        repositorio_mock.listar_todas = Mock(return_value=Transacoes([]))
        
        use_case = ListarTransacoesUseCase(repositorio_mock)
        output = use_case.executar()
        
        assert output.total == 0
        assert len(output.transacoes) == 0
    
    def test_listar_transacoes_com_itens(self):
        """Deve listar transações com itens."""
        fluxo = self._criar_fluxo_teste()
        
        transacao1 = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={}
        )
        resultado = ResultadoExecucao.sucesso()
        transacao1.concluir_com_sucesso(resultado)
        
        transacao2 = Transacao(
            identificador="trans2",
            fluxo=fluxo,
            dados_entrada={}
        )
        
        repositorio_mock = Mock()
        repositorio_mock.listar_todas = Mock(return_value=Transacoes([transacao1, transacao2]))
        
        use_case = ListarTransacoesUseCase(repositorio_mock)
        output = use_case.executar()
        
        assert output.total == 2
        assert output.transacoes[0].identificador == "trans1"
        assert output.transacoes[0].sucesso is True

