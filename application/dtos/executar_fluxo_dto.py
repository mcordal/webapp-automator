"""DTOs para executar fluxo."""

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class ExecutarFluxoInput:
    """Input: Dados para executar fluxo."""
    
    identificador_fluxo: str
    valores: Dict[str, str]
    headless: bool = True
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.identificador_fluxo or not self.identificador_fluxo.strip():
            raise ValueError("Identificador do fluxo é obrigatório")


@dataclass(frozen=True)
class ExecutarFluxoOutput:
    """Output: Resultado da execução do fluxo."""
    
    transacao_id: str
    status: str
    mensagens_capturadas: int
    sucesso: bool

