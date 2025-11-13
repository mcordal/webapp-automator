"""Testes de integração da API de transações."""

import pytest
from presentation.app import criar_app
from presentation.config import AppConfig


@pytest.fixture
def client():
    """Cria cliente de teste Flask."""
    config = AppConfig.desenvolvimento()
    app = criar_app(config)
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        yield client


@pytest.fixture
def fluxo_criado(client):
    """Cria um fluxo para testes."""
    response = client.post('/api/fluxos', json={
        'nome': 'Fluxo Transacao',
        'descricao': 'Fluxo para testes de transação',
        'url_inicial': 'https://google.com',
        'acoes': [
            {
                'ordem': 1,
                'tipo': 'navegacao',
                'acao': 'navegar_url',
                'seletor': 'body',
                'descricao': 'Abrir Google',
                'metadados': {'url': 'https://google.com'}
            }
        ]
    })
    return response.json['identificador']


def test_listar_transacoes(client):
    """Testa listagem de transações via API."""
    response = client.get('/api/transacoes')
    
    assert response.status_code == 200
    assert 'transacoes' in response.json
    assert 'total' in response.json


def test_obter_transacao_inexistente(client):
    """Testa obtenção de transação inexistente."""
    response = client.get('/api/transacoes/transacao-inexistente')
    
    assert response.status_code == 404
    assert response.json['erro']


def test_executar_fluxo_invalido(client):
    """Testa execução de fluxo inexistente."""
    response = client.post('/api/transacoes/executar', json={
        'fluxo_id': 'fluxo-inexistente',
        'valores': {}
    })
    
    assert response.status_code == 404
    assert response.json['erro']


def test_executar_lote_invalido(client):
    """Testa execução de lote com fluxo inexistente."""
    response = client.post('/api/transacoes/executar-lote', json={
        'fluxo_id': 'fluxo-inexistente',
        'lote_valores': [{'campo': 'valor'}]
    })
    
    # Lote captura erros e retorna resultado com erro, não 404
    assert response.status_code == 200
    assert response.json['total'] == 1
    assert response.json['erro'] == 1
    assert response.json['sucesso'] == 0

