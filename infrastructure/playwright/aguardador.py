"""Executa ações de espera."""

from domain.entities.acao import Acao
from domain.value_objects.timeout import Timeout
from infrastructure.playwright.page_wrapper import PageWrapper


class Aguardador:
    """Classe responsável por executar ações de espera."""
    
    def __init__(self, page: PageWrapper) -> None:
        self._page = page
    
    def executar(self, acao: Acao) -> None:
        """Executa uma ação de espera."""
        if not acao.eh_aguardar():
            raise TypeError("Ação não é de espera")
        
        if self._eh_aguardar_ajax(acao):
            self._aguardar_ajax()
            return
        
        if self._eh_aguardar_elemento(acao):
            self._aguardar_elemento(acao)
            return
        
        raise ValueError(f"Ação de espera desconhecida: {acao.metadados.get('acao', 'desconhecida')}")
    
    def _eh_aguardar_elemento(self, acao: Acao) -> bool:
        """Verifica se a ação é aguardar elemento."""
        return True
    
    def _eh_aguardar_ajax(self, acao: Acao) -> bool:
        """Verifica se a ação é aguardar AJAX."""
        return acao.metadados.get('acao') == 'aguardar_ajax'
    
    def _aguardar_elemento(self, acao: Acao) -> None:
        """Aguarda um elemento aparecer."""
        timeout_ms = acao.timeout.milissegundos if acao.timeout else 5000
        timeout = Timeout(timeout_ms)
        self._page.aguardar_seletor(acao.seletor, timeout)
    
    def _aguardar_ajax(self) -> None:
        """Aguarda requisições AJAX terminarem."""
        page_nativo = self._page.obter_page_nativo()
        page_nativo.wait_for_load_state('networkidle')

