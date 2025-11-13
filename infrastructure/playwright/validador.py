"""Executa ações de validação."""

from domain.entities.acao import Acao
from domain.value_objects.mensagem import Mensagem, TipoMensagem
from infrastructure.playwright.page_wrapper import PageWrapper


class Validador:
    """Classe responsável por executar ações de validação."""
    
    def __init__(self, page: PageWrapper) -> None:
        self._page = page
    
    def executar(self, acao: Acao) -> Mensagem:
        """Executa uma ação de validação."""
        if not acao.eh_validacao():
            raise TypeError("Ação não é de validação")
        
        if self._eh_verificar_mensagem_sucesso(acao):
            return self._verificar_mensagem_sucesso(acao)
        
        if self._eh_verificar_elemento_visivel(acao):
            return self._verificar_elemento_visivel(acao)
        
        if self._eh_capturar_valor(acao):
            return self._capturar_valor(acao)
        
        raise ValueError(f"Ação de validação desconhecida: {acao.metadados.get('acao', 'desconhecida')}")
    
    def _eh_verificar_mensagem_sucesso(self, acao: Acao) -> bool:
        """Verifica se a ação é verificar mensagem de sucesso."""
        return acao.metadados.get('acao') == 'verificar_mensagem_sucesso'
    
    def _eh_verificar_elemento_visivel(self, acao: Acao) -> bool:
        """Verifica se a ação é verificar elemento visível."""
        return acao.metadados.get('acao') == 'verificar_elemento_visivel'
    
    def _eh_capturar_valor(self, acao: Acao) -> bool:
        """Verifica se a ação é capturar valor."""
        return acao.metadados.get('acao') == 'capturar_valor'
    
    def _verificar_mensagem_sucesso(self, acao: Acao) -> Mensagem:
        """Verifica mensagem de sucesso."""
        texto = self._page.obter_texto(acao.seletor)
        return Mensagem(texto=texto, tipo=TipoMensagem.SUCESSO)
    
    def _verificar_elemento_visivel(self, acao: Acao) -> Mensagem:
        """Verifica se elemento está visível."""
        visivel = self._page.esta_visivel(acao.seletor)
        
        if not visivel:
            raise AssertionError(f"Elemento {acao.seletor} não está visível")
        
        return Mensagem(texto="Elemento visível", tipo=TipoMensagem.SUCESSO)
    
    def _capturar_valor(self, acao: Acao) -> Mensagem:
        """Captura valor de um elemento."""
        texto = self._page.obter_texto(acao.seletor)
        return Mensagem(texto=texto, tipo=TipoMensagem.AVISO)

