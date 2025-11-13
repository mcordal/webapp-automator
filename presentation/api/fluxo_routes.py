"""Rotas de fluxos."""

from flask import Blueprint, request
from presentation.serializers.request_serializer import RequestSerializer
from presentation.serializers.response_serializer import ResponseSerializer
from application.casos_uso.obter_fluxo import ObterFluxoInput


def criar_fluxo_routes(container):
    """Factory: Cria blueprint de rotas de fluxos."""
    fluxo_bp = Blueprint('fluxos', __name__, url_prefix='/api/fluxos')
    
    @fluxo_bp.route('', methods=['POST'])
    def gravar_fluxo():
        """POST /api/fluxos - Grava novo fluxo."""
        input_dto = RequestSerializer.para_gravar_fluxo_input(request)
        use_case = container.obter_gravar_fluxo_use_case()
        output = use_case.executar(input_dto)
        return ResponseSerializer.serializar_gravar_fluxo_output(output)
    
    @fluxo_bp.route('', methods=['GET'])
    def listar_fluxos():
        """GET /api/fluxos - Lista todos os fluxos."""
        use_case = container.obter_listar_fluxos_use_case()
        output = use_case.executar()
        return ResponseSerializer.serializar_listar_fluxos_output(output)
    
    @fluxo_bp.route('/<identificador>', methods=['GET'])
    def obter_fluxo(identificador: str):
        """GET /api/fluxos/{id} - Obtém detalhes de um fluxo."""
        input_dto = ObterFluxoInput(identificador=identificador)
        use_case = container.obter_obter_fluxo_use_case()
        output = use_case.executar(input_dto)
        return ResponseSerializer.serializar_obter_fluxo_output(output)
    
    return fluxo_bp

