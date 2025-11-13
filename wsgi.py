"""WSGI entry point para deployment em produção."""

from presentation.app import criar_app
from presentation.config import AppConfig

app = criar_app(AppConfig.producao())

