"""Caso de uso: Listar todos os fluxos cadastrados."""

from dataclasses import dataclass
from typing import List
from infrastructure.repositories.fluxo_repository import FluxoRepository


@dataclass(frozen=True)
class FluxoResumo:
    """DTO: Resumo de um fluxo para listagem."""
    
    identificador: str
    nome: str
    descricao: str
    quantidade_acoes: int


@dataclass(frozen=True)
class ListarFluxosOutput:
    """Output: Lista de fluxos."""
    
    fluxos: List[FluxoResumo]
    total: int


class ListarFluxosUseCase:
    """Caso de uso: Listar todos os fluxos cadastrados."""
    
    def __init__(self, repositorio: FluxoRepository) -> None:
        self._repositorio = repositorio
    
    def executar(self) -> ListarFluxosOutput:
        """Executa o caso de uso."""
        fluxos = self._repositorio.listar_todos()
        resumos = self._criar_resumos(fluxos)
        return ListarFluxosOutput(
            fluxos=resumos,
            total=len(resumos)
        )
    
    def _criar_resumos(self, fluxos) -> List[FluxoResumo]:
        """Cria resumos de fluxos."""
        return [self._criar_resumo(f) for f in fluxos]
    
    def _criar_resumo(self, fluxo) -> FluxoResumo:
        """Cria um resumo de fluxo."""
        return FluxoResumo(
            identificador=fluxo.identificador,
            nome=fluxo.nome,
            descricao=fluxo.descricao,
            quantidade_acoes=fluxo.quantidade_acoes()
        )

