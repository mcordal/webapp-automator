"""Caso de uso: Listar todas as transações."""

from dataclasses import dataclass
from typing import List
from infrastructure.repositories.transacao_repository import TransacaoRepository


@dataclass(frozen=True)
class TransacaoResumo:
    """DTO: Resumo de uma transação para listagem."""
    
    identificador: str
    fluxo_identificador: str
    status: str
    sucesso: bool
    timestamp_inicio: str | None
    timestamp_fim: str | None


@dataclass(frozen=True)
class ListarTransacoesOutput:
    """Output: Lista de transações."""
    
    transacoes: List[TransacaoResumo]
    total: int


class ListarTransacoesUseCase:
    """Caso de uso: Listar todas as transações."""
    
    def __init__(self, repositorio: TransacaoRepository) -> None:
        self._repositorio = repositorio
    
    def executar(self) -> ListarTransacoesOutput:
        """Executa o caso de uso."""
        transacoes = self._repositorio.listar_todas()
        resumos = self._criar_resumos(transacoes)
        return ListarTransacoesOutput(
            transacoes=resumos,
            total=len(resumos)
        )
    
    def _criar_resumos(self, transacoes) -> List[TransacaoResumo]:
        """Cria resumos de transações."""
        return [self._criar_resumo(t) for t in transacoes]
    
    def _criar_resumo(self, transacao) -> TransacaoResumo:
        """Cria um resumo de transação."""
        timestamp_inicio = None
        if transacao.timestamp_inicio:
            timestamp_inicio = transacao.timestamp_inicio.isoformat()
        
        timestamp_fim = None
        if transacao.timestamp_fim:
            timestamp_fim = transacao.timestamp_fim.isoformat()
        
        return TransacaoResumo(
            identificador=transacao.identificador,
            fluxo_identificador=transacao.fluxo.identificador,
            status=transacao.status.value,
            sucesso=transacao.foi_sucesso(),
            timestamp_inicio=timestamp_inicio,
            timestamp_fim=timestamp_fim
        )

