"""Caso de uso: Executar fluxo múltiplas vezes com dados diferentes."""

from typing import List
from application.dtos.executar_lote_dto import ExecutarLoteInput, ExecutarLoteOutput
from application.dtos.executar_fluxo_dto import ExecutarFluxoInput, ExecutarFluxoOutput
from application.casos_uso.executar_fluxo import ExecutarFluxoUseCase


class ExecutarLoteUseCase:
    """Caso de uso: Executar fluxo múltiplas vezes com dados diferentes."""
    
    def __init__(self, executar_fluxo_use_case: ExecutarFluxoUseCase) -> None:
        self._executar_fluxo = executar_fluxo_use_case
    
    def executar(self, input_dto: ExecutarLoteInput) -> ExecutarLoteOutput:
        """Executa o caso de uso."""
        resultados = []
        for valores in input_dto.lote_valores:
            resultado = self._executar_um(
                input_dto.identificador_fluxo,
                valores,
                input_dto.headless
            )
            resultados.append(resultado)
        return self._construir_output(resultados)
    
    def _executar_um(
        self, identificador_fluxo: str, valores: dict, headless: bool
    ) -> ExecutarFluxoOutput:
        """Executa uma única execução."""
        input_fluxo = ExecutarFluxoInput(
            identificador_fluxo=identificador_fluxo,
            valores=valores,
            headless=headless
        )
        
        try:
            return self._executar_fluxo.executar(input_fluxo)
        except Exception:
            return self._criar_resultado_erro()
    
    def _criar_resultado_erro(self) -> ExecutarFluxoOutput:
        """Cria resultado de erro."""
        return ExecutarFluxoOutput(
            transacao_id="",
            status="erro",
            mensagens_capturadas=0,
            sucesso=False
        )
    
    def _construir_output(self, resultados: List[ExecutarFluxoOutput]) -> ExecutarLoteOutput:
        """Constrói o DTO de output."""
        total = len(resultados)
        sucesso = sum(1 for r in resultados if r.sucesso)
        erro = total - sucesso
        transacoes_ids = [r.transacao_id for r in resultados if r.sucesso]
        
        return ExecutarLoteOutput(
            total=total,
            sucesso=sucesso,
            erro=erro,
            transacoes_ids=transacoes_ids
        )

