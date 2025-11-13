"""Wrapper: Encapsula playwright.Page com interface limpa."""

from playwright.sync_api import Page, Browser
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.value_objects.timeout import Timeout


class PageWrapper:
    """Wrapper que encapsula playwright.Page com interface limpa."""
    
    def __init__(self, browser: Browser, timeout_padrao: Timeout) -> None:
        self._page = self._criar_pagina(browser)
        self._configurar_timeout(timeout_padrao)
    
    def _criar_pagina(self, browser: Browser) -> Page:
        """Cria uma nova página no browser."""
        return browser.new_page()
    
    def _configurar_timeout(self, timeout: Timeout) -> None:
        """Configura o timeout padrão da página."""
        self._page.set_default_timeout(timeout.milissegundos)
    
    def navegar_para(self, url: URL) -> None:
        """Navega para uma URL."""
        self._page.goto(str(url))
    
    def clicar_em(self, seletor: SeletorCSS) -> None:
        """Clica em um elemento."""
        self._page.click(str(seletor))
    
    def preencher(self, seletor: SeletorCSS, valor: str) -> None:
        """Preenche um campo de texto."""
        self._page.fill(str(seletor), valor)
    
    def obter_texto(self, seletor: SeletorCSS) -> str:
        """Obtém o texto de um elemento."""
        locator = self._page.locator(str(seletor))
        texto = locator.text_content()
        
        if not texto:
            return ""
        
        return texto
    
    def esta_visivel(self, seletor: SeletorCSS) -> bool:
        """Verifica se um elemento está visível."""
        locator = self._page.locator(str(seletor))
        return locator.is_visible()
    
    def aguardar_seletor(self, seletor: SeletorCSS, timeout: Timeout) -> None:
        """Aguarda um seletor aparecer."""
        self._page.wait_for_selector(
            str(seletor),
            timeout=timeout.milissegundos
        )
    
    def fechar(self) -> None:
        """Fecha a página."""
        self._page.close()
    
    def obter_page_nativo(self) -> Page:
        """Retorna o Page nativo do Playwright."""
        return self._page

