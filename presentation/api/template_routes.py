"""Rotas para templates HTML."""

from flask import Blueprint, render_template

template_bp = Blueprint('templates', __name__)


@template_bp.route('/')
def index():
    """Página principal."""
    return render_template('index.html')


@template_bp.route('/gravar')
def gravar():
    """Página de gravação."""
    return render_template('gravar.html')


@template_bp.route('/executar')
def executar():
    """Página de execução."""
    return render_template('executar.html')


@template_bp.route('/relatorios')
def relatorios():
    """Página de relatórios."""
    return render_template('relatorios.html')

