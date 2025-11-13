"""First Class Collection: Lista de fluxos."""

from typing import Iterator
from domain.entities.fluxo import Fluxo


class Fluxos:
    """Collection que encapsula uma lista de fluxos."""
    
    def __init__(self, fluxos: list[Fluxo]) -> None:
        self._fluxos = fluxos
    
    def __iter__(self) -> Iterator[Fluxo]:
        return iter(self._fluxos)
    
    def quantidade(self) -> int:
        """Retorna a quantidade de fluxos."""
        return len(self._fluxos)
    
    def buscar_por_identificador(self, identificador: str) -> Fluxo | None:
        """Busca um fluxo pelo identificador."""
        for fluxo in self._fluxos:
            if fluxo.identificador == identificador:
                return fluxo
        return None
    
    def fluxos_com_mais_acoes(self, quantidade_minima: int) -> 'Fluxos':
        """Retorna fluxos com quantidade mínima de ações."""
        return Fluxos([
            fluxo for fluxo in self._fluxos
            if fluxo.quantidade_acoes() >= quantidade_minima
        ])

