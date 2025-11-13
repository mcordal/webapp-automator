"""Serviço de domínio: Executa ações de um fluxo."""

from domain.entities.fluxo import Fluxo
from domain.entities.resultado_execucao import ResultadoExecucao


class ExecutorAcoes:
    """Serviço de domínio responsável por executar ações de um fluxo."""
    
    def __init__(self, executor_infraestrutura) -> None:
        """executor_infraestrutura pode ser ExecutorPlaywright ou mock."""
        self._executor = executor_infraestrutura
    
    def executar_fluxo_completo(
        self, fluxo: Fluxo, valores: dict
    ) -> ResultadoExecucao:
        """Executa um fluxo completo."""
        self._validar_fluxo(fluxo)
        return self._executor.executar_fluxo(fluxo, valores)
    
    def _validar_fluxo(self, fluxo: Fluxo) -> None:
        """Valida se o fluxo pode ser executado."""
        if fluxo.quantidade_acoes() == 0:
            raise ValueError("Fluxo não possui ações")

