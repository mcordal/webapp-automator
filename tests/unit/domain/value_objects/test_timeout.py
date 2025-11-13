"""Testes para Timeout."""

import pytest
from domain.value_objects.timeout import Timeout


class TestTimeout:
    """Testes para o Value Object Timeout."""
    
    def test_criar_timeout_valido(self):
        """Deve criar um timeout válido."""
        timeout = Timeout(5000)
        assert timeout.milissegundos == 5000
    
    def test_timeout_negativo_levanta_excecao(self):
        """Deve levantar exceção para timeout negativo."""
        with pytest.raises(ValueError, match="não pode ser negativo"):
            Timeout(-100)
    
    def test_timeout_zero_aceito(self):
        """Deve aceitar timeout zero."""
        timeout = Timeout(0)
        assert timeout.milissegundos == 0
    
    def test_timeout_muito_longo_levanta_excecao(self):
        """Deve levantar exceção para timeout muito longo."""
        with pytest.raises(ValueError, match="muito longo"):
            Timeout(300001)
    
    def test_timeout_limite_aceito(self):
        """Deve aceitar timeout no limite."""
        timeout = Timeout(300000)
        assert timeout.milissegundos == 300000
    
    def test_converter_para_segundos(self):
        """Deve converter milissegundos para segundos."""
        timeout = Timeout(5000)
        assert timeout.em_segundos() == 5.0

