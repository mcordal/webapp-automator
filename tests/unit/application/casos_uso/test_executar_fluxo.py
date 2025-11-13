"""Testes para ExecutarFluxoUseCase."""

import pytest
from unittest.mock import Mock
from application.casos_uso.executar_fluxo import ExecutarFluxoUseCase
from application.dtos.executar_fluxo_dto import ExecutarFluxoInput
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.entities.resultado_execucao import ResultadoExecucao


class TestExecutarFluxoUseCase:
    """Testes para ExecutarFluxoUseCase."""
    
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
    
    def test_executar_fluxo_com_sucesso(self):
        """Deve executar fluxo com sucesso."""
        repositorio_fluxos_mock = Mock()
        repositorio_transacoes_mock = Mock()
        fluxo = self._criar_fluxo_teste()
        repositorio_fluxos_mock.buscar_por_id = Mock(return_value=fluxo)
        
        use_case = ExecutarFluxoUseCase(
            repositorio_fluxos_mock,
            repositorio_transacoes_mock
        )
        
        # Mock do executor para evitar abrir browser real
        executor_playwright_mock = Mock()
        executor_acoes_mock = Mock()
        resultado = ResultadoExecucao.sucesso()
        executor_acoes_mock.executar_fluxo_completo = Mock(return_value=resultado)
        executor_playwright_mock.iniciar = Mock()
        executor_playwright_mock.finalizar = Mock()
        
        # Substituir método interno
        use_case._executar_com_playwright = Mock(return_value=resultado)
        
        input_dto = ExecutarFluxoInput(
            identificador_fluxo="fluxo1",
            valores={"nome": "João"},
            headless=True
        )
        
        output = use_case.executar(input_dto)
        
        assert output.sucesso
        assert output.transacao_id is not None
        repositorio_transacoes_mock.salvar.assert_called_once()
    
    def test_executar_fluxo_inexistente_levanta_excecao(self):
        """Deve levantar exceção para fluxo inexistente."""
        repositorio_fluxos_mock = Mock()
        repositorio_transacoes_mock = Mock()
        repositorio_fluxos_mock.buscar_por_id = Mock(return_value=None)
        
        use_case = ExecutarFluxoUseCase(
            repositorio_fluxos_mock,
            repositorio_transacoes_mock
        )
        
        input_dto = ExecutarFluxoInput(
            identificador_fluxo="inexistente",
            valores={},
            headless=True
        )
        
        with pytest.raises(EntidadeNaoEncontradaError):
            use_case.executar(input_dto)

