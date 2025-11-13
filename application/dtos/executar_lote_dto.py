"""DTOs para executar lote."""

from dataclasses import dataclass
from typing import List, Dict


@dataclass(frozen=True)
class ExecutarLoteInput:
    """Input: Dados para executar fluxo em lote."""
    
    identificador_fluxo: str
    lote_valores: List[Dict[str, str]]
    headless: bool = True
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.identificador_fluxo or not self.identificador_fluxo.strip():
            raise ValueError("Identificador do fluxo é obrigatório")
        
        if not self.lote_valores:
            raise ValueError("Lote deve ter pelo menos um conjunto de valores")


@dataclass(frozen=True)
class ExecutarLoteOutput:
    """Output: Resultado da execução em lote."""
    
    total: int
    sucesso: int
    erro: int
    transacoes_ids: List[str]

