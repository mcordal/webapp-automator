"""Orquestrador: Executa fluxos completos usando Playwright."""

from typing import Optional
from domain.entities.fluxo import Fluxo
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.mensagem import Mensagem
from infrastructure.playwright.configuracao_playwright import ConfiguracaoPlaywright
from infrastructure.playwright.browser_factory import BrowserFactory
from infrastructure.playwright.page_wrapper import PageWrapper
from infrastructure.playwright.navegador import Navegador
from infrastructure.playwright.preenchedor import Preenchedor
from infrastructure.playwright.aguardador import Aguardador
from infrastructure.playwright.validador import Validador
from playwright.sync_api import Browser


class ExecutorPlaywright:
    """Orquestrador que executa fluxos completos usando Playwright."""
    
    def __init__(self, config: ConfiguracaoPlaywright) -> None:
        self._config = config
        self._factory: Optional[BrowserFactory] = None
        self._browser: Optional[Browser] = None
        self._page: Optional[PageWrapper] = None
    
    def iniciar(self) -> None:
        """Inicia o executor (cria browser e página)."""
        self._factory = BrowserFactory(self._config)
        self._browser = self._factory.criar_browser()
        self._page = PageWrapper(self._browser, self._config.timeout_padrao)
    
    def executar_fluxo(self, fluxo: Fluxo, valores: dict) -> ResultadoExecucao:
        """Executa um fluxo completo."""
        navegador = Navegador(self._page)
        preenchedor = Preenchedor(self._page)
        aguardador = Aguardador(self._page)
        validador = Validador(self._page)
        
        mensagens_coletadas = []
        
        for acao in fluxo.acoes:
            mensagem = self._executar_acao(
                acao, valores,
                navegador, preenchedor, aguardador, validador
            )
            
            if mensagem:
                mensagens_coletadas.append(mensagem)
        
        return ResultadoExecucao.sucesso(Mensagens(mensagens_coletadas))
    
    def _executar_acao(
        self, acao, valores,
        navegador, preenchedor, aguardador, validador
    ) -> Optional[Mensagem]:
        """Executa uma ação específica."""
        if acao.eh_navegacao():
            navegador.executar(acao)
            return None
        
        if acao.eh_entrada():
            preenchedor.executar(acao, valores)
            return None
        
        if acao.eh_aguardar():
            aguardador.executar(acao)
            return None
        
        if acao.eh_validacao():
            return validador.executar(acao)
        
        return None
    
    def finalizar(self) -> None:
        """Finaliza o executor (fecha página e browser)."""
        if self._page:
            self._page.fechar()
        
        if self._browser:
            self._browser.close()
        
        if self._factory:
            self._factory.finalizar()

