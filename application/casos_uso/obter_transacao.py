"""Caso de uso: Obter detalhes de uma transação específica."""

from dataclasses import dataclass
from typing import List, Dict
from infrastructure.repositories.transacao_repository import TransacaoRepository
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError
from domain.value_objects.mensagem import TipoMensagem


@dataclass(frozen=True)
class ObterTransacaoInput:
    """Input: Identificador da transação."""
    
    identificador: str


@dataclass(frozen=True)
class ObterTransacaoOutput:
    """Output: Detalhes completos da transação."""
    
    identificador: str
    fluxo_identificador: str
    fluxo_nome: str
    dados_entrada: Dict
    status: str
    sucesso: bool
    mensagens: List[Dict]
    timestamp_inicio: str | None
    timestamp_fim: str | None


class ObterTransacaoUseCase:
    """Caso de uso: Obter detalhes de uma transação específica."""
    
    def __init__(self, repositorio: TransacaoRepository) -> None:
        self._repositorio = repositorio
    
    def executar(self, input_dto: ObterTransacaoInput) -> ObterTransacaoOutput:
        """Executa o caso de uso."""
        transacao = self._obter_transacao(input_dto.identificador)
        return self._construir_output(transacao)
    
    def _obter_transacao(self, identificador: str):
        """Obtém uma transação do repositório."""
        transacao = self._repositorio.buscar_por_id(identificador)
        if not transacao:
            raise EntidadeNaoEncontradaError("Transacao", identificador)
        return transacao
    
    def _construir_output(self, transacao) -> ObterTransacaoOutput:
        """Constrói o DTO de output."""
        mensagens = self._serializar_mensagens(transacao)
        timestamp_inicio = self._serializar_timestamp(transacao.timestamp_inicio)
        timestamp_fim = self._serializar_timestamp(transacao.timestamp_fim)
        
        return ObterTransacaoOutput(
            identificador=transacao.identificador,
            fluxo_identificador=transacao.fluxo.identificador,
            fluxo_nome=transacao.fluxo.nome,
            dados_entrada=transacao.dados_entrada,
            status=transacao.status.value,
            sucesso=transacao.foi_sucesso(),
            mensagens=mensagens,
            timestamp_inicio=timestamp_inicio,
            timestamp_fim=timestamp_fim
        )
    
    def _serializar_mensagens(self, transacao) -> List[Dict]:
        """Serializa mensagens do resultado."""
        if not transacao.resultado:
            return []
        
        return [
            {
                'texto': msg.texto,
                'tipo': msg.tipo.value
            }
            for msg in transacao.resultado.mensagens
        ]
    
    def _serializar_timestamp(self, timestamp) -> str | None:
        """Serializa timestamp."""
        if not timestamp:
            return None
        return timestamp.isoformat()

