"""Tratamento global de erros da API."""

from flask import Flask
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError
from application.exceptions.application_errors import (
    ApplicationError,
    FluxoJaExisteError,
    ValoresInvalidosError
)
from presentation.serializers.response_serializer import ResponseSerializer


def registrar_error_handlers(app: Flask) -> None:
    """Registra tratadores de erro globais."""
    
    @app.errorhandler(EntidadeNaoEncontradaError)
    def handle_entidade_nao_encontrada(erro):
        return ResponseSerializer.serializar_erro(erro, 404)
    
    @app.errorhandler(FluxoJaExisteError)
    def handle_fluxo_ja_existe(erro):
        return ResponseSerializer.serializar_erro(erro, 409)
    
    @app.errorhandler(ValoresInvalidosError)
    def handle_valores_invalidos(erro):
        return ResponseSerializer.serializar_erro(erro, 400)
    
    @app.errorhandler(ValueError)
    def handle_value_error(erro):
        return ResponseSerializer.serializar_erro(erro, 400)
    
    @app.errorhandler(ApplicationError)
    def handle_application_error(erro):
        return ResponseSerializer.serializar_erro(erro, 400)
    
    @app.errorhandler(Exception)
    def handle_generic_error(erro):
        app.logger.error(f"Erro não tratado: {erro}")
        return ResponseSerializer.serializar_erro(
            Exception("Erro interno do servidor"),
            500
        )

