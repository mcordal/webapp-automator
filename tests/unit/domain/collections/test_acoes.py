"""Testes para Acoes."""

import pytest
from domain.collections.acoes import Acoes
from domain.entities.acao import Acao, TipoAcao
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL


class TestAcoes:
    """Testes para a Collection Acoes."""
    
    def test_criar_acoes_vazias(self):
        """Deve criar uma coleção vazia de ações."""
        acoes = Acoes([])
        assert acoes.quantidade() == 0
    
    def test_acoes_ordenadas_por_ordem(self):
        """Deve ordenar ações pela ordem."""
        seletor1 = SeletorCSS("#botao1")
        seletor2 = SeletorCSS("#botao2")
        acao1 = Acao(ordem=2, tipo=TipoAcao.ENTRADA, seletor=seletor1, descricao="Segunda")
        acao2 = Acao(ordem=1, tipo=TipoAcao.ENTRADA, seletor=seletor2, descricao="Primeira")
        acoes = Acoes([acao1, acao2])
        lista_acoes = list(acoes)
        assert lista_acoes[0].ordem == 1
        assert lista_acoes[1].ordem == 2
    
    def test_acoes_ordem_duplicada_levanta_excecao(self):
        """Deve levantar exceção para ordens duplicadas."""
        seletor1 = SeletorCSS("#botao1")
        seletor2 = SeletorCSS("#botao2")
        acao1 = Acao(ordem=1, tipo=TipoAcao.ENTRADA, seletor=seletor1, descricao="Ação 1")
        acao2 = Acao(ordem=1, tipo=TipoAcao.ENTRADA, seletor=seletor2, descricao="Ação 2")
        with pytest.raises(ValueError, match="ordens duplicadas"):
            Acoes([acao1, acao2])
    
    def test_filtrar_acoes_navegacao(self):
        """Deve filtrar apenas ações de navegação."""
        seletor1 = SeletorCSS("#botao")
        seletor2 = SeletorCSS("#campo")
        url = URL("https://example.com")
        acao_nav = Acao(ordem=1, tipo=TipoAcao.NAVEGACAO, seletor=seletor1, descricao="Navegar", url=url)
        acao_ent = Acao(ordem=2, tipo=TipoAcao.ENTRADA, seletor=seletor2, descricao="Preencher")
        acoes = Acoes([acao_nav, acao_ent])
        acoes_nav = acoes.acoes_de_navegacao()
        assert acoes_nav.quantidade() == 1
        assert list(acoes_nav)[0].eh_navegacao()
    
    def test_filtrar_acoes_entrada(self):
        """Deve filtrar apenas ações de entrada."""
        seletor1 = SeletorCSS("#botao")
        seletor2 = SeletorCSS("#campo")
        acao_nav = Acao(ordem=1, tipo=TipoAcao.ENTRADA, seletor=seletor1, descricao="Ação 1")
        acao_ent = Acao(ordem=2, tipo=TipoAcao.ENTRADA, seletor=seletor2, descricao="Ação 2")
        acoes = Acoes([acao_nav, acao_ent])
        acoes_ent = acoes.acoes_de_entrada()
        assert acoes_ent.quantidade() == 2

