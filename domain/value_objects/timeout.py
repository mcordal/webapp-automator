"""Value Object: Timeout em milissegundos."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Timeout:
    """Value Object que encapsula um timeout válido em milissegundos."""
    
    milissegundos: int
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if self.milissegundos < 0:
            raise ValueError("Timeout não pode ser negativo")
        
        if self.milissegundos > 300000:
            raise ValueError("Timeout muito longo (máximo 5 minutos)")
    
    def em_segundos(self) -> float:
        """Retorna o timeout em segundos."""
        return self.milissegundos / 1000.0

