"""Executa ações de entrada de dados."""

from domain.entities.acao import Acao
from infrastructure.playwright.page_wrapper import PageWrapper


class Preenchedor:
    """Classe responsável por executar ações de entrada de dados."""
    
    def __init__(self, page: PageWrapper) -> None:
        self._page = page
    
    def executar(self, acao: Acao, valores: dict) -> None:
        """Executa uma ação de entrada."""
        if not acao.eh_entrada():
            raise TypeError("Ação não é de entrada")
        
        if self._eh_selecionar(acao):
            self._selecionar(acao, valores)
            return
        
        if self._eh_marcar_checkbox(acao):
            self._marcar_checkbox(acao, valores)
            return
        
        if self._eh_preencher(acao):
            self._preencher(acao, valores)
            return
        
        raise ValueError(f"Ação de entrada desconhecida: {acao.metadados.get('acao', 'desconhecida')}")
    
    def _eh_preencher(self, acao: Acao) -> bool:
        """Verifica se a ação é preencher."""
        return True
    
    def _eh_selecionar(self, acao: Acao) -> bool:
        """Verifica se a ação é selecionar."""
        return acao.metadados.get('acao') == 'selecionar'
    
    def _eh_marcar_checkbox(self, acao: Acao) -> bool:
        """Verifica se a ação é marcar checkbox."""
        return acao.metadados.get('acao') == 'marcar_checkbox'
    
    def _preencher(self, acao: Acao, valores: dict) -> None:
        """Preenche um campo."""
        variavel = acao.variavel or acao.metadados.get('variavel', '')
        valor = valores.get(variavel, '')
        self._page.preencher(acao.seletor, str(valor))
    
    def _selecionar(self, acao: Acao, valores: dict) -> None:
        """Seleciona uma opção."""
        variavel = acao.variavel or acao.metadados.get('variavel', '')
        valor = valores.get(variavel, '')
        page_nativo = self._page.obter_page_nativo()
        page_nativo.select_option(str(acao.seletor), valor)
    
    def _marcar_checkbox(self, acao: Acao, valores: dict) -> None:
        """Marca ou desmarca um checkbox."""
        page_nativo = self._page.obter_page_nativo()
        deve_marcar = acao.metadados.get('valor', True)
        
        if deve_marcar:
            page_nativo.check(str(acao.seletor))
            return
        
        page_nativo.uncheck(str(acao.seletor))

