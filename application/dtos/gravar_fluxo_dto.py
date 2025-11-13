"""DTOs para gravar fluxo."""

from dataclasses import dataclass
from typing import List, Dict


@dataclass(frozen=True)
class GravarFluxoInput:
    """Input: Dados para gravar novo fluxo."""
    
    nome: str
    descricao: str
    url_inicial: str
    acoes_raw: List[Dict]
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.nome or not self.nome.strip():
            raise ValueError("Nome do fluxo é obrigatório")
        
        if not self.descricao or not self.descricao.strip():
            raise ValueError("Descrição do fluxo é obrigatória")
        
        if not self.url_inicial or not self.url_inicial.strip():
            raise ValueError("URL inicial é obrigatória")
        
        if not self.acoes_raw:
            raise ValueError("Fluxo deve ter pelo menos uma ação")


@dataclass(frozen=True)
class GravarFluxoOutput:
    """Output: Resultado da gravação do fluxo."""
    
    identificador: str
    nome: str
    quantidade_acoes: int
    sucesso: bool

