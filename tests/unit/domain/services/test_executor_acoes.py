"""Testes para ExecutorAcoes."""

import pytest
from unittest.mock import Mock
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.value_objects.seletor_css import SeletorCSS
from domain.services.executor_acoes import ExecutorAcoes


class TestExecutorAcoes:
    """Testes para ExecutorAcoes."""
    
    def test_executar_fluxo_completo(self):
        """Deve executar um fluxo completo."""
        executor_mock = Mock()
        resultado_esperado = ResultadoExecucao.sucesso()
        executor_mock.executar_fluxo = Mock(return_value=resultado_esperado)
        
        executor_acoes = ExecutorAcoes(executor_mock)
        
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
        fluxo = Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
        
        valores = {"nome": "João"}
        resultado = executor_acoes.executar_fluxo_completo(fluxo, valores)
        
        assert resultado == resultado_esperado
        executor_mock.executar_fluxo.assert_called_once_with(fluxo, valores)
    
    def test_executar_fluxo_sem_acoes_levanta_excecao(self):
        """Deve levantar exceção para fluxo sem ações."""
        executor_mock = Mock()
        executor_acoes = ExecutorAcoes(executor_mock)
        
        # Criar um mock de fluxo sem ações
        fluxo_mock = Mock()
        fluxo_mock.quantidade_acoes = Mock(return_value=0)
        
        with pytest.raises(ValueError, match="não possui ações"):
            executor_acoes._validar_fluxo(fluxo_mock)
