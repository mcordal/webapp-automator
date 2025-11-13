"""Testes para GravarFluxoUseCase."""

import pytest
from unittest.mock import Mock
from application.casos_uso.gravar_fluxo import GravarFluxoUseCase
from application.dtos.gravar_fluxo_dto import GravarFluxoInput
from application.exceptions.application_errors import FluxoJaExisteError


class TestGravarFluxoUseCase:
    """Testes para GravarFluxoUseCase."""
    
    def test_gravar_fluxo_com_sucesso(self):
        """Deve gravar um fluxo com sucesso."""
        repositorio_mock = Mock()
        repositorio_mock.existe = Mock(return_value=False)
        repositorio_mock.salvar = Mock()
        
        use_case = GravarFluxoUseCase(repositorio_mock)
        
        input_dto = GravarFluxoInput(
            nome="Teste Google",
            descricao="Busca no Google",
            url_inicial="https://google.com",
            acoes_raw=[
                {
                    'ordem': 1,
                    'tipo': 'navegacao',
                    'seletor': 'body',
                    'descricao': 'Abrir Google',
                    'url': 'https://google.com',
                    'metadados': {}
                }
            ]
        )
        
        output = use_case.executar(input_dto)
        
        assert output.sucesso
        assert output.identificador == "teste-google"
        assert output.quantidade_acoes == 1
        repositorio_mock.salvar.assert_called_once()
    
    def test_gravar_fluxo_duplicado_levanta_excecao(self):
        """Deve levantar exceção para fluxo duplicado."""
        repositorio_mock = Mock()
        repositorio_mock.existe = Mock(return_value=True)
        
        use_case = GravarFluxoUseCase(repositorio_mock)
        
        input_dto = GravarFluxoInput(
            nome="Teste",
            descricao="Desc",
            url_inicial="https://example.com",
            acoes_raw=[
                {
                    'ordem': 1,
                    'tipo': 'entrada',
                    'seletor': '#campo',
                    'descricao': 'Preencher'
                }
            ]
        )
        
        with pytest.raises(FluxoJaExisteError):
            use_case.executar(input_dto)
    
    def test_gerar_identificador_remove_espacos(self):
        """Deve gerar identificador removendo espaços."""
        repositorio_mock = Mock()
        repositorio_mock.existe = Mock(return_value=False)
        repositorio_mock.salvar = Mock()
        
        use_case = GravarFluxoUseCase(repositorio_mock)
        
        input_dto = GravarFluxoInput(
            nome="Meu Fluxo de Teste",
            descricao="Descrição",
            url_inicial="https://example.com",
            acoes_raw=[
                {
                    'ordem': 1,
                    'tipo': 'entrada',
                    'seletor': '#campo',
                    'descricao': 'Teste'
                }
            ]
        )
        
        output = use_case.executar(input_dto)
        assert output.identificador == "meu-fluxo-de-teste"

