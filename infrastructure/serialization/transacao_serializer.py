"""Serializer para entidade Transacao."""

from datetime import datetime
from domain.entities.transacao import Transacao, StatusTransacao
from domain.entities.fluxo import Fluxo
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.mensagem import Mensagem, TipoMensagem
from infrastructure.serialization.fluxo_serializer import FluxoSerializer


class TransacaoSerializer:
    """Classe responsável por serializar e deserializar Transacoes."""
    
    def __init__(self) -> None:
        self._fluxo_serializer = FluxoSerializer()
    
    def to_dict(self, transacao: Transacao) -> dict:
        """Converte uma Transacao para dicionário."""
        resultado = {
            'identificador': transacao.identificador,
            'fluxo': self._fluxo_serializer.to_dict(transacao.fluxo),
            'dados_entrada': transacao.dados_entrada,
            'status': transacao.status.value
        }
        
        if transacao.resultado:
            resultado['resultado'] = self._serializar_resultado(transacao.resultado)
        
        if transacao.timestamp_inicio:
            resultado['timestamp_inicio'] = transacao.timestamp_inicio.isoformat()
        
        if transacao.timestamp_fim:
            resultado['timestamp_fim'] = transacao.timestamp_fim.isoformat()
        
        return resultado
    
    def from_dict(self, dados: dict) -> Transacao:
        """Converte um dicionário para Transacao."""
        fluxo = self._fluxo_serializer.from_dict(dados['fluxo'])
        status = StatusTransacao(dados['status'])
        
        resultado = self._deserializar_resultado(dados)
        timestamp_inicio = self._deserializar_timestamp(dados.get('timestamp_inicio'))
        timestamp_fim = self._deserializar_timestamp(dados.get('timestamp_fim'))
        
        transacao = Transacao(
            identificador=dados['identificador'],
            fluxo=fluxo,
            dados_entrada=dados['dados_entrada'],
            resultado=resultado,
            status=status,
            timestamp_inicio=timestamp_inicio,
            timestamp_fim=timestamp_fim
        )
        
        return transacao
    
    def _serializar_resultado(self, resultado: ResultadoExecucao) -> dict:
        """Serializa um resultado de execução."""
        return {
            'sucesso': resultado.sucesso,
            'mensagens': self._serializar_mensagens(resultado.mensagens),
            'timestamp': resultado.timestamp.isoformat()
        }
    
    def _deserializar_resultado(self, dados: dict) -> ResultadoExecucao | None:
        """Deserializa um resultado de execução."""
        if 'resultado' not in dados:
            return None
        
        dados_resultado = dados['resultado']
        mensagens = self._deserializar_mensagens(dados_resultado['mensagens'])
        timestamp = datetime.fromisoformat(dados_resultado['timestamp'])
        
        return ResultadoExecucao(
            timestamp=timestamp,
            mensagens=mensagens,
            sucesso=dados_resultado['sucesso']
        )
    
    def _serializar_mensagens(self, mensagens: Mensagens) -> list[dict]:
        """Serializa uma coleção de mensagens."""
        return [
            {'texto': msg.texto, 'tipo': msg.tipo.value}
            for msg in mensagens
        ]
    
    def _deserializar_mensagens(self, dados_mensagens: list[dict]) -> Mensagens:
        """Deserializa uma lista de mensagens."""
        mensagens = [
            Mensagem(dados['texto'], TipoMensagem(dados['tipo']))
            for dados in dados_mensagens
        ]
        return Mensagens(mensagens)
    
    def _deserializar_timestamp(self, valor: str | None) -> datetime | None:
        """Deserializa um timestamp."""
        if not valor:
            return None
        
        return datetime.fromisoformat(valor)

