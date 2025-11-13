"""Testes para URL."""

import pytest
from domain.value_objects.url import URL


class TestURL:
    """Testes para o Value Object URL."""
    
    def test_criar_url_valida(self):
        """Deve criar uma URL válida."""
        url = URL("https://example.com")
        assert str(url) == "https://example.com"
    
    def test_url_vazia_levanta_excecao(self):
        """Deve levantar exceção para URL vazia."""
        with pytest.raises(ValueError, match="não pode ser vazia"):
            URL("")
    
    def test_url_sem_esquema_levanta_excecao(self):
        """Deve levantar exceção para URL sem esquema."""
        with pytest.raises(ValueError, match="esquema"):
            URL("example.com")
    
    def test_url_sem_dominio_levanta_excecao(self):
        """Deve levantar exceção para URL sem domínio."""
        with pytest.raises(ValueError, match="domínio"):
            URL("http://")
    
    def test_url_http_aceita(self):
        """Deve aceitar URL com http."""
        url = URL("http://example.com")
        assert str(url) == "http://example.com"
    
    def test_url_https_aceita(self):
        """Deve aceitar URL com https."""
        url = URL("https://example.com/path")
        assert str(url) == "https://example.com/path"

