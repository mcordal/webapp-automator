"""Testes de integração da API de fluxos."""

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


def test_health_check(client):
    """Testa endpoint de health check."""
    response = client.get('/health')
    
    assert response.status_code == 200
    assert response.json['status'] == 'ok'
    assert response.json['servico'] == 'webapp-automator'


def test_gravar_fluxo(client):
    """Testa gravação de fluxo via API."""
    import time
    nome_unico = f'Teste API {int(time.time())}'
    
    response = client.post('/api/fluxos', json={
        'nome': nome_unico,
        'descricao': 'Fluxo de teste via API',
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
    
    assert response.status_code == 201
    assert response.json['sucesso']
    assert response.json['quantidade_acoes'] == 1


def test_listar_fluxos(client):
    """Testa listagem de fluxos via API."""
    # Criar fluxo primeiro
    client.post('/api/fluxos', json={
        'nome': 'Fluxo Teste',
        'descricao': 'Descrição teste',
        'url_inicial': 'https://google.com',
        'acoes': [
            {
                'ordem': 1,
                'tipo': 'navegacao',
                'acao': 'navegar_url',
                'seletor': 'body',
                'descricao': 'Abrir',
                'metadados': {'url': 'https://google.com'}
            }
        ]
    })
    
    # Listar
    response = client.get('/api/fluxos')
    
    assert response.status_code == 200
    assert response.json['total'] >= 1
    assert len(response.json['fluxos']) >= 1


def test_obter_fluxo(client):
    """Testa obtenção de fluxo específico via API."""
    import time
    nome_unico = f'Fluxo Detalhes {int(time.time())}'
    
    # Criar fluxo
    criar_response = client.post('/api/fluxos', json={
        'nome': nome_unico,
        'descricao': 'Fluxo para obter detalhes',
        'url_inicial': 'https://google.com',
        'acoes': [
            {
                'ordem': 1,
                'tipo': 'navegacao',
                'acao': 'navegar_url',
                'seletor': 'body',
                'descricao': 'Abrir',
                'metadados': {'url': 'https://google.com'}
            }
        ]
    })
    
    assert criar_response.status_code == 201
    identificador = criar_response.json['identificador']
    
    # Obter detalhes
    response = client.get(f'/api/fluxos/{identificador}')
    
    assert response.status_code == 200
    assert response.json['identificador'] == identificador
    assert len(response.json['acoes']) == 1


def test_obter_fluxo_inexistente(client):
    """Testa obtenção de fluxo inexistente."""
    response = client.get('/api/fluxos/fluxo-inexistente')
    
    assert response.status_code == 404
    assert response.json['erro']


def test_gravar_fluxo_duplicado(client):
    """Testa gravação de fluxo duplicado."""
    dados = {
        'nome': 'Fluxo Duplicado',
        'descricao': 'Teste duplicado',
        'url_inicial': 'https://google.com',
        'acoes': [
            {
                'ordem': 1,
                'tipo': 'navegacao',
                'acao': 'navegar_url',
                'seletor': 'body',
                'descricao': 'Abrir',
                'metadados': {'url': 'https://google.com'}
            }
        ]
    }
    
    # Primeira criação
    client.post('/api/fluxos', json=dados)
    
    # Tentativa de duplicar
    response = client.post('/api/fluxos', json=dados)
    
    assert response.status_code == 409
    assert response.json['erro']

