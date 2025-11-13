"""Value Object: URL válida."""

from dataclasses import dataclass
from urllib.parse import urlparse


@dataclass(frozen=True)
class URL:
    """Value Object que encapsula uma URL válida."""
    
    valor: str
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.valor or not self.valor.strip():
            raise ValueError("URL não pode ser vazia")
        
        resultado_parse = urlparse(self.valor)
        if not resultado_parse.scheme:
            raise ValueError("URL deve ter um esquema (http:// ou https://)")
        
        if not resultado_parse.netloc:
            raise ValueError("URL deve ter um domínio válido")
    
    def __str__(self) -> str:
        return self.valor

