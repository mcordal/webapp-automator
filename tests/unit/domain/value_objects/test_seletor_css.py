"""Testes para SeletorCSS."""

import pytest
from domain.value_objects.seletor_css import SeletorCSS


class TestSeletorCSS:
    """Testes para o Value Object SeletorCSS."""
    
    def test_criar_seletor_valido(self):
        """Deve criar um seletor CSS válido."""
        seletor = SeletorCSS("#botao")
        assert str(seletor) == "#botao"
    
    def test_seletor_vazio_levanta_excecao(self):
        """Deve levantar exceção para seletor vazio."""
        with pytest.raises(ValueError, match="não pode ser vazio"):
            SeletorCSS("")
    
    def test_seletor_apenas_espacos_levanta_excecao(self):
        """Deve levantar exceção para seletor apenas com espaços."""
        with pytest.raises(ValueError, match="não pode ser vazio"):
            SeletorCSS("   ")
    
    def test_seletor_com_espacos_aceito(self):
        """Deve aceitar seletor com espaços nas extremidades."""
        seletor = SeletorCSS("  #botao  ")
        assert str(seletor) == "  #botao  "
    
    def test_seletor_imutavel(self):
        """Seletor deve ser imutável (frozen dataclass)."""
        seletor = SeletorCSS("#botao")
        with pytest.raises(Exception):
            seletor.valor = "#outro"

