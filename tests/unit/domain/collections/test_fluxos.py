"""Testes para Fluxos."""

from domain.collections.fluxos import Fluxos
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS


class TestFluxos:
    """Testes para a Collection Fluxos."""
    
    def _criar_fluxo(self, identificador: str, quantidade_acoes: int = 1) -> Fluxo:
        """Helper para criar fluxo de teste."""
        acoes_lista = []
        for i in range(quantidade_acoes):
            seletor = SeletorCSS(f"#campo{i}")
            acao = Acao(
                ordem=i+1,
                tipo=TipoAcao.ENTRADA,
                seletor=seletor,
                descricao=f"Ação {i+1}"
            )
            acoes_lista.append(acao)
        acoes = Acoes(acoes_lista)
        from domain.value_objects.url import URL
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador=identificador,
            nome=f"Fluxo {identificador}",
            descricao=f"Descrição do fluxo {identificador}",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_criar_fluxos_vazios(self):
        """Deve criar uma coleção vazia de fluxos."""
        fluxos = Fluxos([])
        assert fluxos.quantidade() == 0
    
    def test_buscar_fluxo_por_identificador(self):
        """Deve buscar um fluxo pelo identificador."""
        fluxo1 = self._criar_fluxo("fluxo1")
        fluxo2 = self._criar_fluxo("fluxo2")
        fluxos = Fluxos([fluxo1, fluxo2])
        encontrado = fluxos.buscar_por_identificador("fluxo1")
        assert encontrado is not None
        assert encontrado.identificador == "fluxo1"
    
    def test_buscar_fluxo_inexistente_retorna_none(self):
        """Deve retornar None para fluxo inexistente."""
        fluxo = self._criar_fluxo("fluxo1")
        fluxos = Fluxos([fluxo])
        encontrado = fluxos.buscar_por_identificador("inexistente")
        assert encontrado is None
    
    def test_filtrar_fluxos_com_mais_acoes(self):
        """Deve filtrar fluxos com quantidade mínima de ações."""
        fluxo1 = self._criar_fluxo("fluxo1", quantidade_acoes=2)
        fluxo2 = self._criar_fluxo("fluxo2", quantidade_acoes=5)
        fluxo3 = self._criar_fluxo("fluxo3", quantidade_acoes=1)
        fluxos = Fluxos([fluxo1, fluxo2, fluxo3])
        filtrados = fluxos.fluxos_com_mais_acoes(quantidade_minima=3)
        assert filtrados.quantidade() == 1
        assert list(filtrados)[0].identificador == "fluxo2"

