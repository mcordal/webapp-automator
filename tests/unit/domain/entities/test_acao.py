"""Testes para Acao."""

import pytest
from domain.entities.acao import Acao, TipoAcao
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL


class TestAcao:
    """Testes para a Entidade Acao."""
    
    def test_criar_acao_navegacao(self):
        """Deve criar uma ação de navegação."""
        seletor = SeletorCSS("#botao")
        url = URL("https://example.com")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.NAVEGACAO,
            seletor=seletor,
            descricao="Clicar no botão",
            url=url
        )
        assert acao.eh_navegacao()
        assert not acao.eh_entrada()
    
    def test_criar_acao_entrada(self):
        """Deve criar uma ação de entrada."""
        seletor = SeletorCSS("#campo")
        acao = Acao(
            ordem=2,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Preencher campo",
            variavel="nome"
        )
        assert acao.eh_entrada()
        assert not acao.eh_navegacao()
    
    def test_acao_navegacao_sem_url_levanta_excecao(self):
        """Deve levantar exceção se ação de navegação não tiver URL."""
        seletor = SeletorCSS("#botao")
        with pytest.raises(ValueError, match="requer URL"):
            Acao(
                ordem=1,
                tipo=TipoAcao.NAVEGACAO,
                seletor=seletor,
                descricao="Navegar",
                url=None
            )
    
    def test_acao_ordem_zero_levanta_excecao(self):
        """Deve levantar exceção para ordem zero ou negativa."""
        seletor = SeletorCSS("#botao")
        with pytest.raises(ValueError, match="maior que zero"):
            Acao(
                ordem=0,
                tipo=TipoAcao.ENTRADA,
                seletor=seletor,
                descricao="Teste"
            )
    
    def test_acao_descricao_vazia_levanta_excecao(self):
        """Deve levantar exceção para descrição vazia."""
        seletor = SeletorCSS("#botao")
        with pytest.raises(ValueError, match="não pode ser vazia"):
            Acao(
                ordem=1,
                tipo=TipoAcao.ENTRADA,
                seletor=seletor,
                descricao=""
            )

