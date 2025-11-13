"""Testes para TransacaoSerializer."""

from datetime import datetime
from domain.entities.transacao import Transacao, StatusTransacao
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.seletor_css import SeletorCSS
from infrastructure.serialization.transacao_serializer import TransacaoSerializer


class TestTransacaoSerializer:
    """Testes para TransacaoSerializer."""
    
    def _criar_fluxo_teste(self) -> Fluxo:
        """Helper para criar fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        from domain.value_objects.url import URL
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_serializar_transacao_simples(self):
        """Deve serializar uma transação simples."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={"nome": "João"}
        )
        
        serializer = TransacaoSerializer()
        resultado = serializer.to_dict(transacao)
        
        assert resultado['identificador'] == "trans1"
        assert resultado['status'] == "pendente"
        assert resultado['dados_entrada'] == {"nome": "João"}
    
    def test_deserializar_transacao_simples(self):
        """Deve deserializar uma transação simples."""
        dados = {
            'identificador': 'trans1',
            'fluxo': {
                'identificador': 'fluxo1',
                'nome': 'Fluxo Teste',
                'descricao': 'Descrição do fluxo',
                'url_inicial': 'https://example.com',
                'acoes': [
                    {
                        'ordem': 1,
                        'tipo': 'entrada',
                        'seletor': '#botao',
                        'descricao': 'Teste'
                    }
                ]
            },
            'dados_entrada': {'nome': 'João'},
            'status': 'pendente'
        }
        
        serializer = TransacaoSerializer()
        transacao = serializer.from_dict(dados)
        
        assert transacao.identificador == "trans1"
        assert transacao.status == StatusTransacao.PENDENTE
        assert transacao.dados_entrada == {"nome": "João"}
    
    def test_serializar_transacao_com_resultado(self):
        """Deve serializar transação com resultado."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={}
        )
        transacao.iniciar()
        resultado = ResultadoExecucao.sucesso()
        transacao.concluir_com_sucesso(resultado)
        
        serializer = TransacaoSerializer()
        dados = serializer.to_dict(transacao)
        
        assert 'resultado' in dados
        assert dados['resultado']['sucesso'] is True
        assert 'timestamp_inicio' in dados
        assert 'timestamp_fim' in dados

