"""Testes para ConfiguracaoPlaywright."""

import pytest
from domain.value_objects.timeout import Timeout
from infrastructure.playwright.configuracao_playwright import ConfiguracaoPlaywright


class TestConfiguracaoPlaywright:
    """Testes para ConfiguracaoPlaywright."""
    
    def test_criar_configuracao_padrao(self):
        """Deve criar configuração padrão."""
        config = ConfiguracaoPlaywright.padrao()
        assert config.headless is True
        assert config.slow_mo == 0
        assert config.timeout_padrao.milissegundos == 30000
    
    def test_criar_configuracao_debug(self):
        """Deve criar configuração de debug."""
        config = ConfiguracaoPlaywright.debug()
        assert config.headless is False
        assert config.slow_mo == 500
        assert config.timeout_padrao.milissegundos == 60000
    
    def test_slow_mo_negativo_levanta_excecao(self):
        """Deve levantar exceção para slow_mo negativo."""
        timeout = Timeout(30000)
        with pytest.raises(ValueError, match="não pode ser negativo"):
            ConfiguracaoPlaywright(
                headless=True,
                slow_mo=-1,
                timeout_padrao=timeout
            )
    
    def test_slow_mo_muito_alto_levanta_excecao(self):
        """Deve levantar exceção para slow_mo muito alto."""
        timeout = Timeout(30000)
        with pytest.raises(ValueError, match="muito alto"):
            ConfiguracaoPlaywright(
                headless=True,
                slow_mo=10001,
                timeout_padrao=timeout
            )

