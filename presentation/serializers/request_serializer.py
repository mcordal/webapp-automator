"""Serializer: Converte requisições HTTP em DTOs de entrada."""

from flask import Request
from application.dtos.gravar_fluxo_dto import GravarFluxoInput
from application.dtos.executar_fluxo_dto import ExecutarFluxoInput
from application.dtos.executar_lote_dto import ExecutarLoteInput


class RequestSerializer:
    """Serializer: Converte requisições HTTP em DTOs de entrada."""
    
    @staticmethod
    def para_gravar_fluxo_input(request: Request) -> GravarFluxoInput:
        """Converte requisição em GravarFluxoInput."""
        dados = request.get_json()
        return GravarFluxoInput(
            nome=dados['nome'],
            descricao=dados.get('descricao', ''),
            url_inicial=dados['url_inicial'],
            acoes_raw=dados['acoes']
        )
    
    @staticmethod
    def para_executar_fluxo_input(request: Request) -> ExecutarFluxoInput:
        """Converte requisição em ExecutarFluxoInput."""
        dados = request.get_json()
        return ExecutarFluxoInput(
            identificador_fluxo=dados['fluxo_id'],
            valores=dados.get('valores', {}),
            headless=dados.get('headless', True)
        )
    
    @staticmethod
    def para_executar_lote_input(request: Request) -> ExecutarLoteInput:
        """Converte requisição em ExecutarLoteInput."""
        dados = request.get_json()
        return ExecutarLoteInput(
            identificador_fluxo=dados['fluxo_id'],
            lote_valores=dados['lote_valores'],
            headless=dados.get('headless', True)
        )

