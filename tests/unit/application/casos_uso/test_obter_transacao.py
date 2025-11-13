"""Testes para ObterTransacaoUseCase."""

import pytest
from unittest.mock import Mock
from application.casos_uso.obter_transacao import ObterTransacaoUseCase, ObterTransacaoInput
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError
from domain.entities.transacao import Transacao, StatusTransacao
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.value_objects.mensagem import Mensagem, TipoMensagem


class TestObterTransacaoUseCase:
    """Testes para ObterTransacaoUseCase."""
    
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
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_obter_transacao_existente(self):
        """Deve obter transação existente."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={"nome": "João"}
        )
        transacao.iniciar()
        resultado = ResultadoExecucao.sucesso()
        transacao.concluir_com_sucesso(resultado)
        
        repositorio_mock = Mock()
        repositorio_mock.buscar_por_id = Mock(return_value=transacao)
        
        use_case = ObterTransacaoUseCase(repositorio_mock)
        input_dto = ObterTransacaoInput(identificador="trans1")
        output = use_case.executar(input_dto)
        
        assert output.identificador == "trans1"
        assert output.fluxo_identificador == "fluxo1"
        assert output.sucesso is True
        assert output.status == "concluida"
    
    def test_obter_transacao_inexistente_levanta_excecao(self):
        """Deve levantar exceção para transação inexistente."""
        repositorio_mock = Mock()
        repositorio_mock.buscar_por_id = Mock(return_value=None)
        
        use_case = ObterTransacaoUseCase(repositorio_mock)
        input_dto = ObterTransacaoInput(identificador="inexistente")
        
        with pytest.raises(EntidadeNaoEncontradaError):
            use_case.executar(input_dto)
    
    def test_obter_transacao_com_mensagens(self):
        """Deve obter transação com mensagens."""
        fluxo = self._criar_fluxo_teste()
        transacao = Transacao(
            identificador="trans1",
            fluxo=fluxo,
            dados_entrada={}
        )
        mensagem = Mensagem("Sucesso!", TipoMensagem.SUCESSO)
        mensagens = Mensagens([mensagem])
        resultado = ResultadoExecucao.sucesso(mensagens)
        transacao.concluir_com_sucesso(resultado)
        
        repositorio_mock = Mock()
        repositorio_mock.buscar_por_id = Mock(return_value=transacao)
        
        use_case = ObterTransacaoUseCase(repositorio_mock)
        input_dto = ObterTransacaoInput(identificador="trans1")
        output = use_case.executar(input_dto)
        
        assert len(output.mensagens) == 1
        assert output.mensagens[0]['texto'] == "Sucesso!"

