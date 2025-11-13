"""Value Object: Seletor CSS válido."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SeletorCSS:
    """Value Object que encapsula um seletor CSS válido."""
    
    valor: str
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.valor or not self.valor.strip():
            raise ValueError("Seletor CSS não pode ser vazio")
    
    def __str__(self) -> str:
        return self.valor

