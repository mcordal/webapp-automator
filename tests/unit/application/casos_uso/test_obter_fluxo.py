"""Testes para ObterFluxoUseCase."""

import pytest
from unittest.mock import Mock
from application.casos_uso.obter_fluxo import ObterFluxoUseCase, ObterFluxoInput
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL


class TestObterFluxoUseCase:
    """Testes para ObterFluxoUseCase."""
    
    def _criar_fluxo_teste(self) -> Fluxo:
        """Helper para criar fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste",
            variavel="nome"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_obter_fluxo_existente(self):
        """Deve obter fluxo existente."""
        fluxo = self._criar_fluxo_teste()
        repositorio_mock = Mock()
        repositorio_mock.buscar_por_id = Mock(return_value=fluxo)
        
        use_case = ObterFluxoUseCase(repositorio_mock)
        input_dto = ObterFluxoInput(identificador="fluxo1")
        output = use_case.executar(input_dto)
        
        assert output.identificador == "fluxo1"
        assert output.nome == "Fluxo Teste"
        assert output.descricao == "Descrição do fluxo"
        assert output.url_inicial == "https://example.com"
        assert len(output.acoes) == 1
    
    def test_obter_fluxo_inexistente_levanta_excecao(self):
        """Deve levantar exceção para fluxo inexistente."""
        repositorio_mock = Mock()
        repositorio_mock.buscar_por_id = Mock(return_value=None)
        
        use_case = ObterFluxoUseCase(repositorio_mock)
        input_dto = ObterFluxoInput(identificador="inexistente")
        
        with pytest.raises(EntidadeNaoEncontradaError):
            use_case.executar(input_dto)

