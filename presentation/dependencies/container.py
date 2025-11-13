"""Container: Gerencia criação e injeção de dependências."""

from infrastructure.storage.storage_config import StorageConfig
from infrastructure.storage.json_storage import JsonStorage
from infrastructure.repositories.fluxo_repository import FluxoRepositoryJson
from infrastructure.repositories.transacao_repository import TransacaoRepositoryJson
from infrastructure.serialization.fluxo_serializer import FluxoSerializer
from infrastructure.serialization.transacao_serializer import TransacaoSerializer
from application.casos_uso.gravar_fluxo import GravarFluxoUseCase
from application.casos_uso.executar_fluxo import ExecutarFluxoUseCase
from application.casos_uso.executar_lote import ExecutarLoteUseCase
from application.casos_uso.listar_fluxos import ListarFluxosUseCase
from application.casos_uso.obter_fluxo import ObterFluxoUseCase
from application.casos_uso.listar_transacoes import ListarTransacoesUseCase
from application.casos_uso.obter_transacao import ObterTransacaoUseCase
from presentation.config import AppConfig


class DependencyContainer:
    """Container: Gerencia criação e injeção de dependências."""
    
    def __init__(self, config: AppConfig) -> None:
        self._config = config
        self._storage = None
        self._serializer_fluxo = None
        self._serializer_transacao = None
        self._repo_fluxos = None
        self._repo_transacoes = None
    
    def obter_gravar_fluxo_use_case(self) -> GravarFluxoUseCase:
        """Obtém caso de uso para gravar fluxo."""
        return GravarFluxoUseCase(self._obter_repo_fluxos())
    
    def obter_executar_fluxo_use_case(self) -> ExecutarFluxoUseCase:
        """Obtém caso de uso para executar fluxo."""
        return ExecutarFluxoUseCase(
            self._obter_repo_fluxos(),
            self._obter_repo_transacoes()
        )
    
    def obter_executar_lote_use_case(self) -> ExecutarLoteUseCase:
        """Obtém caso de uso para executar lote."""
        return ExecutarLoteUseCase(
            self.obter_executar_fluxo_use_case()
        )
    
    def obter_listar_fluxos_use_case(self) -> ListarFluxosUseCase:
        """Obtém caso de uso para listar fluxos."""
        return ListarFluxosUseCase(self._obter_repo_fluxos())
    
    def obter_obter_fluxo_use_case(self) -> ObterFluxoUseCase:
        """Obtém caso de uso para obter fluxo."""
        return ObterFluxoUseCase(self._obter_repo_fluxos())
    
    def obter_listar_transacoes_use_case(self) -> ListarTransacoesUseCase:
        """Obtém caso de uso para listar transações."""
        return ListarTransacoesUseCase(self._obter_repo_transacoes())
    
    def obter_obter_transacao_use_case(self) -> ObterTransacaoUseCase:
        """Obtém caso de uso para obter transação."""
        return ObterTransacaoUseCase(self._obter_repo_transacoes())
    
    def _obter_storage(self) -> JsonStorage:
        """Obtém instância de storage."""
        if self._storage is None:
            storage_config = StorageConfig(self._config.storage_dir)
            self._storage = JsonStorage(storage_config)
        return self._storage
    
    def _obter_serializer_fluxo(self) -> FluxoSerializer:
        """Obtém serializer de fluxos."""
        if self._serializer_fluxo is None:
            self._serializer_fluxo = FluxoSerializer()
        return self._serializer_fluxo
    
    def _obter_serializer_transacao(self) -> TransacaoSerializer:
        """Obtém serializer de transações."""
        if self._serializer_transacao is None:
            self._serializer_transacao = TransacaoSerializer()
        return self._serializer_transacao
    
    def _obter_repo_fluxos(self) -> FluxoRepositoryJson:
        """Obtém repositório de fluxos."""
        if self._repo_fluxos is None:
            self._repo_fluxos = FluxoRepositoryJson(
                self._obter_storage(),
                self._obter_serializer_fluxo()
            )
        return self._repo_fluxos
    
    def _obter_repo_transacoes(self) -> TransacaoRepositoryJson:
        """Obtém repositório de transações."""
        if self._repo_transacoes is None:
            self._repo_transacoes = TransacaoRepositoryJson(
                self._obter_storage(),
                self._obter_serializer_transacao()
            )
        return self._repo_transacoes

