"""Caso de uso: Executar fluxo de automação."""

import uuid
from application.dtos.executar_fluxo_dto import ExecutarFluxoInput, ExecutarFluxoOutput
from infrastructure.repositories.fluxo_repository import FluxoRepository
from infrastructure.repositories.transacao_repository import TransacaoRepository
from infrastructure.repositories.repository_errors import EntidadeNaoEncontradaError
from domain.services.executor_acoes import ExecutorAcoes
from domain.entities.transacao import Transacao, StatusTransacao
from infrastructure.playwright.configuracao_playwright import ConfiguracaoPlaywright
from infrastructure.playwright.executor_playwright import ExecutorPlaywright


class ExecutarFluxoUseCase:
    """Caso de uso: Executar fluxo de automação."""
    
    def __init__(
        self,
        repositorio_fluxos: FluxoRepository,
        repositorio_transacoes: TransacaoRepository
    ) -> None:
        self._repositorio_fluxos = repositorio_fluxos
        self._repositorio_transacoes = repositorio_transacoes
    
    def executar(self, input_dto: ExecutarFluxoInput) -> ExecutarFluxoOutput:
        """Executa o caso de uso."""
        fluxo = self._obter_fluxo(input_dto.identificador_fluxo)
        config = self._criar_configuracao(input_dto.headless)
        resultado = self._executar_com_playwright(fluxo, input_dto.valores, config)
        transacao = self._criar_transacao(fluxo, input_dto.valores, resultado)
        self._repositorio_transacoes.salvar(transacao)
        return self._construir_output(transacao)
    
    def _obter_fluxo(self, identificador: str):
        """Obtém um fluxo do repositório."""
        fluxo = self._repositorio_fluxos.buscar_por_id(identificador)
        if not fluxo:
            raise EntidadeNaoEncontradaError("Fluxo", identificador)
        return fluxo
    
    def _criar_configuracao(self, headless: bool) -> ConfiguracaoPlaywright:
        """Cria configuração do Playwright."""
        if headless:
            return ConfiguracaoPlaywright.padrao()
        return ConfiguracaoPlaywright.debug()
    
    def _executar_com_playwright(self, fluxo, valores, config):
        """Executa o fluxo usando Playwright."""
        executor_playwright = ExecutorPlaywright(config)
        executor_acoes = ExecutorAcoes(executor_playwright)
        
        executor_playwright.iniciar()
        resultado = executor_acoes.executar_fluxo_completo(fluxo, valores)
        executor_playwright.finalizar()
        
        return resultado
    
    def _criar_transacao(self, fluxo, valores, resultado):
        """Cria uma transação."""
        identificador = str(uuid.uuid4())
        transacao = Transacao(
            identificador=identificador,
            fluxo=fluxo,
            dados_entrada=valores
        )
        
        transacao.iniciar()
        
        if resultado.foi_sucesso():
            transacao.concluir_com_sucesso(resultado)
            return transacao
        
        transacao.falhar(resultado)
        return transacao
    
    def _construir_output(self, transacao: Transacao) -> ExecutarFluxoOutput:
        """Constrói o DTO de output."""
        mensagens_capturadas = 0
        if transacao.resultado:
            mensagens_capturadas = transacao.resultado.mensagens.quantidade()
        
        return ExecutarFluxoOutput(
            transacao_id=transacao.identificador,
            status=transacao.status.value,
            mensagens_capturadas=mensagens_capturadas,
            sucesso=transacao.foi_sucesso()
        )

