"""Entidade: Resultado de execução."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from domain.collections.mensagens import Mensagens


@dataclass(frozen=True, order=False)
class ResultadoExecucao:
    """Entidade que representa o resultado de uma execução."""
    
    timestamp: datetime
    mensagens: Mensagens
    sucesso: bool
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if self.sucesso and self.mensagens.tem_erros():
            raise ValueError("Resultado de sucesso não pode ter mensagens de erro")
    
    @classmethod
    def sucesso(cls, mensagens: Mensagens | None = None) -> 'ResultadoExecucao':
        """Cria um resultado de sucesso."""
        return cls(
            timestamp=datetime.now(),
            mensagens=mensagens or Mensagens([]),
            sucesso=True
        )
    
    @classmethod
    def falha(cls, mensagens: Mensagens) -> 'ResultadoExecucao':
        """Cria um resultado de falha."""
        return cls(
            timestamp=datetime.now(),
            mensagens=mensagens,
            sucesso=False
        )
    
    def foi_sucesso(self) -> bool:
        """Verifica se a execução foi bem-sucedida."""
        return self.sucesso
    
    def tem_mensagens(self) -> bool:
        """Verifica se há mensagens no resultado."""
        return self.mensagens.quantidade() > 0

