"""Factory: Cria browsers Playwright."""

from typing import Optional
from playwright.sync_api import sync_playwright, Browser, Playwright
from infrastructure.playwright.configuracao_playwright import ConfiguracaoPlaywright


class BrowserFactory:
    """Factory responsável por criar browsers Playwright."""
    
    def __init__(self, config: ConfiguracaoPlaywright) -> None:
        self._config = config
        self._playwright: Optional[Playwright] = None
    
    def criar_browser(self) -> Browser:
        """Cria um novo browser."""
        self._iniciar_playwright()
        return self._lancar_browser()
    
    def _iniciar_playwright(self) -> None:
        """Inicia o contexto Playwright se ainda não estiver iniciado."""
        if self._playwright is None:
            self._playwright = sync_playwright().start()
    
    def _lancar_browser(self) -> Browser:
        """Lança o browser Chromium."""
        return self._playwright.chromium.launch(
            headless=self._config.headless,
            slow_mo=self._config.slow_mo
        )
    
    def finalizar(self) -> None:
        """Finaliza o contexto Playwright."""
        if not self._playwright:
            return
        
        self._playwright.stop()
        self._playwright = None

