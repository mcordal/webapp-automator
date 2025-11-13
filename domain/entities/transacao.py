"""Entidade: Transação executada."""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from domain.entities.fluxo import Fluxo
from domain.entities.resultado_execucao import ResultadoExecucao


class StatusTransacao(Enum):
    """Status possíveis de uma transação."""
    PENDENTE = "pendente"
    EM_EXECUCAO = "em_execucao"
    CONCLUIDA = "concluida"
    FALHADA = "falhada"


@dataclass
class Transacao:
    """Entidade que representa uma execução de fluxo."""
    
    identificador: str
    fluxo: Fluxo
    dados_entrada: dict
    resultado: ResultadoExecucao | None = None
    status: StatusTransacao = StatusTransacao.PENDENTE
    timestamp_inicio: datetime | None = None
    timestamp_fim: datetime | None = None
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.identificador or not self.identificador.strip():
            raise ValueError("Identificador da transação não pode ser vazio")
    
    def iniciar(self) -> None:
        """Marca a transação como iniciada."""
        self.status = StatusTransacao.EM_EXECUCAO
        self.timestamp_inicio = datetime.now()
    
    def concluir_com_sucesso(self, resultado: ResultadoExecucao) -> None:
        """Marca a transação como concluída com sucesso."""
        self.resultado = resultado
        self.status = StatusTransacao.CONCLUIDA
        self.timestamp_fim = datetime.now()
    
    def falhar(self, resultado: ResultadoExecucao) -> None:
        """Marca a transação como falhada."""
        self.resultado = resultado
        self.status = StatusTransacao.FALHADA
        self.timestamp_fim = datetime.now()
    
    def foi_sucesso(self) -> bool:
        """Verifica se a transação foi bem-sucedida."""
        if not self.resultado:
            return False
        return self.resultado.foi_sucesso()
    
    def esta_concluida(self) -> bool:
        """Verifica se a transação está concluída."""
        return self.status == StatusTransacao.CONCLUIDA
    
    def esta_falhada(self) -> bool:
        """Verifica se a transação falhou."""
        return self.status == StatusTransacao.FALHADA

