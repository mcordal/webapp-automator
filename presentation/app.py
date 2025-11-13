"""Flask app factory."""

from flask import Flask
from flask_cors import CORS
import logging
from presentation.config import AppConfig
from presentation.dependencies.container import DependencyContainer
from presentation.api.health_routes import health_bp
from presentation.api.fluxo_routes import criar_fluxo_routes
from presentation.api.transacao_routes import criar_transacao_routes
from presentation.api.error_handlers import registrar_error_handlers


def criar_app(config: AppConfig = None) -> Flask:
    """Factory: Cria aplicação Flask configurada."""
    if config is None:
        config = AppConfig.desenvolvimento()
    
    app = Flask(__name__)
    
    _configurar_app(app, config)
    _configurar_logging(app)
    _configurar_cors(app, config)
    _registrar_blueprints(app, config)
    _registrar_error_handlers(app)
    
    return app


def _configurar_app(app: Flask, config: AppConfig) -> None:
    """Configura aplicação Flask."""
    app.config['DEBUG'] = config.debug
    app.config['JSON_AS_ASCII'] = False


def _configurar_logging(app: Flask) -> None:
    """Configura logging."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def _configurar_cors(app: Flask, config: AppConfig) -> None:
    """Configura CORS."""
    if config.cors_enabled:
        CORS(app)


def _registrar_blueprints(app: Flask, config: AppConfig) -> None:
    """Registra blueprints."""
    container = DependencyContainer(config)
    
    # API REST
    app.register_blueprint(health_bp)
    app.register_blueprint(criar_fluxo_routes(container))
    app.register_blueprint(criar_transacao_routes(container))
    
    # Templates
    from presentation.api.template_routes import template_bp
    app.register_blueprint(template_bp)


def _registrar_error_handlers(app: Flask) -> None:
    """Registra error handlers."""
    registrar_error_handlers(app)

