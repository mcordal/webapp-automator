"""Testes para ListarFluxosUseCase."""

from unittest.mock import Mock
from application.casos_uso.listar_fluxos import ListarFluxosUseCase
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.collections.fluxos import Fluxos


class TestListarFluxosUseCase:
    """Testes para ListarFluxosUseCase."""
    
    def test_listar_fluxos_vazios(self):
        """Deve listar fluxos vazios."""
        repositorio_mock = Mock()
        repositorio_mock.listar_todos = Mock(return_value=Fluxos([]))
        
        use_case = ListarFluxosUseCase(repositorio_mock)
        output = use_case.executar()
        
        assert output.total == 0
        assert len(output.fluxos) == 0
    
    def test_listar_fluxos_com_itens(self):
        """Deve listar fluxos com itens."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        
        fluxo1 = Fluxo(
            identificador="fluxo1",
            nome="Fluxo 1",
            descricao="Descrição 1",
            url_inicial=url_inicial,
            acoes=acoes
        )
        fluxo2 = Fluxo(
            identificador="fluxo2",
            nome="Fluxo 2",
            descricao="Descrição 2",
            url_inicial=url_inicial,
            acoes=acoes
        )
        
        repositorio_mock = Mock()
        repositorio_mock.listar_todos = Mock(return_value=Fluxos([fluxo1, fluxo2]))
        
        use_case = ListarFluxosUseCase(repositorio_mock)
        output = use_case.executar()
        
        assert output.total == 2
        assert output.fluxos[0].identificador == "fluxo1"
        assert output.fluxos[1].identificador == "fluxo2"

