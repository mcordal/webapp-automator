"""Executa ações de navegação."""

from domain.entities.acao import Acao
from domain.value_objects.url import URL
from infrastructure.playwright.page_wrapper import PageWrapper


class Navegador:
    """Classe responsável por executar ações de navegação."""
    
    def __init__(self, page: PageWrapper) -> None:
        self._page = page
    
    def executar(self, acao: Acao) -> None:
        """Executa uma ação de navegação."""
        if not acao.eh_navegacao():
            raise TypeError("Ação não é de navegação")
        
        if self._eh_navegar_url(acao):
            self._navegar_url(acao)
            return
        
        if self._eh_clicar(acao):
            self._clicar(acao)
            return
        
        if self._eh_hover(acao):
            self._hover(acao)
            return
        
        raise ValueError(f"Ação de navegação desconhecida: {acao.metadados.get('acao', 'desconhecida')}")
    
    def _eh_navegar_url(self, acao: Acao) -> bool:
        """Verifica se a ação é navegar para URL."""
        acao_tipo = acao.metadados.get('acao', '')
        return acao.url is not None and acao_tipo != 'clicar' and acao_tipo != 'hover'
    
    def _eh_clicar(self, acao: Acao) -> bool:
        """Verifica se a ação é clicar."""
        return acao.metadados.get('acao') == 'clicar'
    
    def _eh_hover(self, acao: Acao) -> bool:
        """Verifica se a ação é hover."""
        return acao.metadados.get('acao') == 'hover'
    
    def _navegar_url(self, acao: Acao) -> None:
        """Navega para uma URL."""
        if not acao.url:
            raise ValueError("Ação de navegação requer URL")
        
        self._page.navegar_para(acao.url)
    
    def _clicar(self, acao: Acao) -> None:
        """Clica em um elemento."""
        self._page.clicar_em(acao.seletor)
    
    def _hover(self, acao: Acao) -> None:
        """Faz hover sobre um elemento."""
        page_nativo = self._page.obter_page_nativo()
        page_nativo.hover(str(acao.seletor))

