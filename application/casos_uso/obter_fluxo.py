"""Caso de uso: Obter detalhes de um fluxo específico."""

from dataclasses import dataclass
from typing import List, Dict
from infrastructure.repositories.fluxo_repository import FluxoRepository
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError


@dataclass(frozen=True)
class ObterFluxoInput:
    """Input: Identificador do fluxo."""
    
    identificador: str


@dataclass(frozen=True)
class ObterFluxoOutput:
    """Output: Detalhes completos do fluxo."""
    
    identificador: str
    nome: str
    descricao: str
    url_inicial: str
    acoes: List[Dict]


class ObterFluxoUseCase:
    """Caso de uso: Obter detalhes de um fluxo específico."""
    
    def __init__(self, repositorio: FluxoRepository) -> None:
        self._repositorio = repositorio
    
    def executar(self, input_dto: ObterFluxoInput) -> ObterFluxoOutput:
        """Executa o caso de uso."""
        fluxo = self._obter_fluxo(input_dto.identificador)
        return self._construir_output(fluxo)
    
    def _obter_fluxo(self, identificador: str):
        """Obtém um fluxo do repositório."""
        fluxo = self._repositorio.buscar_por_id(identificador)
        if not fluxo:
            raise EntidadeNaoEncontradaError("Fluxo", identificador)
        return fluxo
    
    def _construir_output(self, fluxo) -> ObterFluxoOutput:
        """Constrói o DTO de output."""
        return ObterFluxoOutput(
            identificador=fluxo.identificador,
            nome=fluxo.nome,
            descricao=fluxo.descricao,
            url_inicial=str(fluxo.url_inicial),
            acoes=self._serializar_acoes(fluxo.acoes)
        )
    
    def _serializar_acoes(self, acoes) -> List[Dict]:
        """Serializa uma coleção de ações."""
        return [self._serializar_acao(a) for a in acoes]
    
    def _serializar_acao(self, acao) -> Dict:
        """Serializa uma ação."""
        resultado = {
            'ordem': acao.ordem,
            'tipo': acao.tipo.value,
            'seletor': str(acao.seletor),
            'descricao': acao.descricao,
            'metadados': acao.metadados
        }
        
        if acao.url:
            resultado['url'] = str(acao.url)
        
        if acao.timeout:
            resultado['timeout'] = acao.timeout.milissegundos
        
        if acao.variavel:
            resultado['variavel'] = acao.variavel
        
        return resultado

