"""Repositório de Fluxos."""

from abc import ABC, abstractmethod
from typing import Optional
from domain.entities.fluxo import Fluxo
from domain.collections.fluxos import Fluxos
from infrastructure.repositories.repository_errors import (
    EntidadeNaoEncontradaError,
    EntidadeDuplicadaError
)


class FluxoRepository(ABC):
    """Interface: Repositório de Fluxos."""
    
    @abstractmethod
    def salvar(self, fluxo: Fluxo) -> None:
        """Salva um fluxo."""
        pass
    
    @abstractmethod
    def buscar_por_id(self, identificador: str) -> Optional[Fluxo]:
        """Busca um fluxo pelo identificador."""
        pass
    
    @abstractmethod
    def listar_todos(self) -> Fluxos:
        """Lista todos os fluxos."""
        pass
    
    @abstractmethod
    def existe(self, identificador: str) -> bool:
        """Verifica se um fluxo existe."""
        pass
    
    @abstractmethod
    def remover(self, identificador: str) -> None:
        """Remove um fluxo."""
        pass


class FluxoRepositoryJson(FluxoRepository):
    """Implementação: Repositório de Fluxos em JSON."""
    
    NOME_ARQUIVO = "catalogos.json"
    
    def __init__(self, storage, serializer) -> None:
        self._storage = storage
        self._serializer = serializer
    
    def salvar(self, fluxo: Fluxo) -> None:
        """Salva um fluxo."""
        if self.existe(fluxo.identificador):
            raise EntidadeDuplicadaError("Fluxo", fluxo.identificador)
        
        self._persistir_fluxo(fluxo)
    
    def buscar_por_id(self, identificador: str) -> Optional[Fluxo]:
        """Busca um fluxo pelo identificador."""
        dados = self._ler_dados()
        
        if identificador not in dados:
            return None
        
        return self._deserializar_fluxo(dados[identificador])
    
    def listar_todos(self) -> Fluxos:
        """Lista todos os fluxos."""
        dados = self._ler_dados()
        fluxos = [self._deserializar_fluxo(f) for f in dados.values()]
        return Fluxos(fluxos)
    
    def existe(self, identificador: str) -> bool:
        """Verifica se um fluxo existe."""
        dados = self._ler_dados()
        return identificador in dados
    
    def remover(self, identificador: str) -> None:
        """Remove um fluxo."""
        if not self.existe(identificador):
            raise EntidadeNaoEncontradaError("Fluxo", identificador)
        
        self._remover_fluxo(identificador)
    
    def _ler_dados(self) -> dict:
        """Lê todos os dados do storage."""
        return self._storage.ler(self.NOME_ARQUIVO)
    
    def _persistir_fluxo(self, fluxo: Fluxo) -> None:
        """Persiste um fluxo no storage."""
        dados = self._ler_dados()
        dados[fluxo.identificador] = self._serializer.to_dict(fluxo)
        self._storage.escrever(self.NOME_ARQUIVO, dados)
    
    def _remover_fluxo(self, identificador: str) -> None:
        """Remove um fluxo do storage."""
        dados = self._ler_dados()
        del dados[identificador]
        self._storage.escrever(self.NOME_ARQUIVO, dados)
    
    def _deserializar_fluxo(self, dados: dict) -> Fluxo:
        """Deserializa um fluxo."""
        return self._serializer.from_dict(dados)

