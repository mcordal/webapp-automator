"""First Class Collection: Lista de ações."""

from typing import Iterator
from domain.entities.acao import Acao


class Acoes:
    """Collection que encapsula uma lista de ações."""
    
    def __init__(self, acoes: list[Acao]) -> None:
        self._acoes = sorted(acoes, key=lambda a: a.ordem)
        self._validar()
    
    def _validar(self) -> None:
        ordens = [acao.ordem for acao in self._acoes]
        if len(ordens) != len(set(ordens)):
            raise ValueError("Ações não podem ter ordens duplicadas")
    
    def __iter__(self) -> Iterator[Acao]:
        return iter(self._acoes)
    
    def quantidade(self) -> int:
        """Retorna a quantidade de ações."""
        return len(self._acoes)
    
    def acoes_de_navegacao(self) -> 'Acoes':
        """Retorna apenas ações de navegação."""
        return Acoes([acao for acao in self._acoes if acao.eh_navegacao()])
    
    def acoes_de_entrada(self) -> 'Acoes':
        """Retorna apenas ações de entrada."""
        return Acoes([acao for acao in self._acoes if acao.eh_entrada()])
    
    def acoes_de_validacao(self) -> 'Acoes':
        """Retorna apenas ações de validação."""
        return Acoes([acao for acao in self._acoes if acao.eh_validacao()])

