"""Repositório de Transações."""

from abc import ABC, abstractmethod
from typing import Optional
from domain.entities.transacao import Transacao
from domain.collections.transacoes import Transacoes
from infrastructure.repositories.repository_errors import (
    EntidadeNaoEncontradaError,
    EntidadeDuplicadaError
)


class TransacaoRepository(ABC):
    """Interface: Repositório de Transações."""
    
    @abstractmethod
    def salvar(self, transacao: Transacao) -> None:
        """Salva uma transação."""
        pass
    
    @abstractmethod
    def buscar_por_id(self, identificador: str) -> Optional[Transacao]:
        """Busca uma transação pelo identificador."""
        pass
    
    @abstractmethod
    def listar_todas(self) -> Transacoes:
        """Lista todas as transações."""
        pass
    
    @abstractmethod
    def existe(self, identificador: str) -> bool:
        """Verifica se uma transação existe."""
        pass
    
    @abstractmethod
    def remover(self, identificador: str) -> None:
        """Remove uma transação."""
        pass


class TransacaoRepositoryJson(TransacaoRepository):
    """Implementação: Repositório de Transações em JSON."""
    
    NOME_ARQUIVO = "transacoes.json"
    
    def __init__(self, storage, serializer) -> None:
        self._storage = storage
        self._serializer = serializer
    
    def salvar(self, transacao: Transacao) -> None:
        """Salva uma transação."""
        if self.existe(transacao.identificador):
            raise EntidadeDuplicadaError("Transacao", transacao.identificador)
        
        self._persistir_transacao(transacao)
    
    def buscar_por_id(self, identificador: str) -> Optional[Transacao]:
        """Busca uma transação pelo identificador."""
        dados = self._ler_dados()
        
        if identificador not in dados:
            return None
        
        return self._deserializar_transacao(dados[identificador])
    
    def listar_todas(self) -> Transacoes:
        """Lista todas as transações."""
        dados = self._ler_dados()
        transacoes = [self._deserializar_transacao(t) for t in dados.values()]
        return Transacoes(transacoes)
    
    def existe(self, identificador: str) -> bool:
        """Verifica se uma transação existe."""
        dados = self._ler_dados()
        return identificador in dados
    
    def remover(self, identificador: str) -> None:
        """Remove uma transação."""
        if not self.existe(identificador):
            raise EntidadeNaoEncontradaError("Transacao", identificador)
        
        self._remover_transacao(identificador)
    
    def _ler_dados(self) -> dict:
        """Lê todos os dados do storage."""
        return self._storage.ler(self.NOME_ARQUIVO)
    
    def _persistir_transacao(self, transacao: Transacao) -> None:
        """Persiste uma transação no storage."""
        dados = self._ler_dados()
        dados[transacao.identificador] = self._serializer.to_dict(transacao)
        self._storage.escrever(self.NOME_ARQUIVO, dados)
    
    def _remover_transacao(self, identificador: str) -> None:
        """Remove uma transação do storage."""
        dados = self._ler_dados()
        del dados[identificador]
        self._storage.escrever(self.NOME_ARQUIVO, dados)
    
    def _deserializar_transacao(self, dados: dict) -> Transacao:
        """Deserializa uma transação."""
        return self._serializer.from_dict(dados)

