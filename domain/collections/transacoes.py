"""First Class Collection: Lista de transações."""

from typing import Iterator
from domain.entities.transacao import Transacao


class Transacoes:
    """Collection que encapsula uma lista de transações."""
    
    def __init__(self, transacoes: list[Transacao]) -> None:
        self._transacoes = transacoes
    
    def __iter__(self) -> Iterator[Transacao]:
        return iter(self._transacoes)
    
    def quantidade(self) -> int:
        """Retorna a quantidade de transações."""
        return len(self._transacoes)
    
    def bem_sucedidas(self) -> 'Transacoes':
        """Retorna apenas transações bem-sucedidas."""
        return Transacoes([
            transacao for transacao in self._transacoes
            if transacao.foi_sucesso()
        ])
    
    def falhadas(self) -> 'Transacoes':
        """Retorna apenas transações falhadas."""
        return Transacoes([
            transacao for transacao in self._transacoes
            if transacao.esta_falhada()
        ])
    
    def taxa_sucesso(self) -> float:
        """Calcula a taxa de sucesso das transações."""
        if self.quantidade() == 0:
            return 0.0
        
        bem_sucedidas = self.bem_sucedidas()
        return bem_sucedidas.quantidade() / self.quantidade()
    
    def buscar_por_identificador(self, identificador: str) -> Transacao | None:
        """Busca uma transação pelo identificador."""
        for transacao in self._transacoes:
            if transacao.identificador == identificador:
                return transacao
        return None

