"""Testes para FluxoSerializer."""

from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.value_objects.timeout import Timeout
from infrastructure.serialization.fluxo_serializer import FluxoSerializer


class TestFluxoSerializer:
    """Testes para FluxoSerializer."""
    
    def test_serializar_fluxo_simples(self):
        """Deve serializar um fluxo simples."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Preencher campo"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        fluxo = Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
        
        serializer = FluxoSerializer()
        resultado = serializer.to_dict(fluxo)
        
        assert resultado['identificador'] == "fluxo1"
        assert resultado['nome'] == "Fluxo Teste"
        assert len(resultado['acoes']) == 1
    
    def test_deserializar_fluxo_simples(self):
        """Deve deserializar um fluxo simples."""
        dados = {
            'identificador': 'fluxo1',
            'nome': 'Fluxo Teste',
            'descricao': 'Descrição do fluxo',
            'url_inicial': 'https://example.com',
            'acoes': [
                {
                    'ordem': 1,
                    'tipo': 'entrada',
                    'seletor': '#botao',
                    'descricao': 'Preencher campo'
                }
            ]
        }
        
        serializer = FluxoSerializer()
        fluxo = serializer.from_dict(dados)
        
        assert fluxo.identificador == "fluxo1"
        assert fluxo.nome == "Fluxo Teste"
        assert fluxo.quantidade_acoes() == 1
    
    def test_serializar_e_deserializar_fluxo_completo(self):
        """Deve serializar e deserializar fluxo completo."""
        seletor1 = SeletorCSS("#botao")
        url = URL("https://example.com")
        acao_nav = Acao(
            ordem=1,
            tipo=TipoAcao.NAVEGACAO,
            seletor=seletor1,
            descricao="Navegar",
            url=url
        )
        
        seletor2 = SeletorCSS("#campo")
        timeout = Timeout(5000)
        acao_ent = Acao(
            ordem=2,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor2,
            descricao="Preencher",
            timeout=timeout,
            variavel="nome"
        )
        
        acoes = Acoes([acao_nav, acao_ent])
        url_inicial = URL("https://example.com")
        fluxo_original = Fluxo(
            identificador="fluxo1",
            nome="Fluxo Completo",
            descricao="Descrição completa",
            url_inicial=url_inicial,
            acoes=acoes
        )
        
        serializer = FluxoSerializer()
        dados = serializer.to_dict(fluxo_original)
        fluxo_restaurado = serializer.from_dict(dados)
        
        assert fluxo_restaurado.identificador == fluxo_original.identificador
        assert fluxo_restaurado.nome == fluxo_original.nome
        assert fluxo_restaurado.quantidade_acoes() == 2

