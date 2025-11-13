"""First Class Collection: Lista de mensagens."""

from typing import Iterator
from domain.value_objects.mensagem import Mensagem, TipoMensagem


class Mensagens:
    """Collection que encapsula uma lista de mensagens."""
    
    def __init__(self, mensagens: list[Mensagem]) -> None:
        self._mensagens = mensagens
    
    def __iter__(self) -> Iterator[Mensagem]:
        return iter(self._mensagens)
    
    def quantidade(self) -> int:
        """Retorna a quantidade de mensagens."""
        return len(self._mensagens)
    
    def mensagens_de_erro(self) -> 'Mensagens':
        """Retorna apenas mensagens de erro."""
        return Mensagens([
            mensagem for mensagem in self._mensagens
            if mensagem.eh_erro()
        ])
    
    def mensagens_de_sucesso(self) -> 'Mensagens':
        """Retorna apenas mensagens de sucesso."""
        return Mensagens([
            mensagem for mensagem in self._mensagens
            if mensagem.eh_sucesso()
        ])
    
    def tem_erros(self) -> bool:
        """Verifica se há mensagens de erro."""
        return self.mensagens_de_erro().quantidade() > 0
    
    def tem_sucessos(self) -> bool:
        """Verifica se há mensagens de sucesso."""
        return self.mensagens_de_sucesso().quantidade() > 0

