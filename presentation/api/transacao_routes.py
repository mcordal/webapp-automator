"""Rotas de transações."""

from flask import Blueprint, request
from presentation.serializers.request_serializer import RequestSerializer
from presentation.serializers.response_serializer import ResponseSerializer
from application.casos_uso.obter_transacao import ObterTransacaoInput


def criar_transacao_routes(container):
    """Factory: Cria blueprint de rotas de transações."""
    transacao_bp = Blueprint('transacoes', __name__, url_prefix='/api/transacoes')
    
    @transacao_bp.route('/executar', methods=['POST'])
    def executar_fluxo():
        """POST /api/transacoes/executar - Executa fluxo único."""
        input_dto = RequestSerializer.para_executar_fluxo_input(request)
        use_case = container.obter_executar_fluxo_use_case()
        output = use_case.executar(input_dto)
        return ResponseSerializer.serializar_executar_fluxo_output(output)
    
    @transacao_bp.route('/executar-lote', methods=['POST'])
    def executar_lote():
        """POST /api/transacoes/executar-lote - Executa fluxo múltiplas vezes."""
        input_dto = RequestSerializer.para_executar_lote_input(request)
        use_case = container.obter_executar_lote_use_case()
        output = use_case.executar(input_dto)
        return ResponseSerializer.serializar_executar_lote_output(output)
    
    @transacao_bp.route('', methods=['GET'])
    def listar_transacoes():
        """GET /api/transacoes - Lista todas as transações."""
        use_case = container.obter_listar_transacoes_use_case()
        output = use_case.executar()
        return ResponseSerializer.serializar_listar_transacoes_output(output)
    
    @transacao_bp.route('/<identificador>', methods=['GET'])
    def obter_transacao(identificador: str):
        """GET /api/transacoes/{id} - Obtém detalhes de uma transação."""
        input_dto = ObterTransacaoInput(identificador=identificador)
        use_case = container.obter_obter_transacao_use_case()
        output = use_case.executar(input_dto)
        return ResponseSerializer.serializar_obter_transacao_output(output)
    
    return transacao_bp

