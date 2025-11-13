"""Caso de uso: Gravar novo fluxo de automação."""

import re
from typing import List, Dict
from application.dtos.gravar_fluxo_dto import GravarFluxoInput, GravarFluxoOutput
from application.exceptions.application_errors import FluxoJaExisteError
from infrastructure.repositories.fluxo_repository import FluxoRepository
from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.value_objects.timeout import Timeout


class GravarFluxoUseCase:
    """Caso de uso: Gravar novo fluxo de automação."""
    
    def __init__(self, repositorio: FluxoRepository) -> None:
        self._repositorio = repositorio
    
    def executar(self, input_dto: GravarFluxoInput) -> GravarFluxoOutput:
        """Executa o caso de uso."""
        identificador = self._gerar_identificador(input_dto.nome)
        self._verificar_fluxo_nao_existe(identificador)
        fluxo = self._construir_fluxo(identificador, input_dto)
        self._repositorio.salvar(fluxo)
        return self._construir_output(fluxo)
    
    def _gerar_identificador(self, nome: str) -> str:
        """Gera identificador a partir do nome (slug)."""
        identificador = nome.lower()
        identificador = re.sub(r'[^a-z0-9\s-]', '', identificador)
        identificador = re.sub(r'\s+', '-', identificador)
        identificador = re.sub(r'-+', '-', identificador)
        return identificador.strip('-')
    
    def _verificar_fluxo_nao_existe(self, identificador: str) -> None:
        """Verifica se o fluxo já existe."""
        if self._repositorio.existe(identificador):
            raise FluxoJaExisteError(identificador)
    
    def _construir_fluxo(
        self, identificador: str, input_dto: GravarFluxoInput
    ) -> Fluxo:
        """Constrói uma entidade Fluxo."""
        acoes = self._construir_acoes(input_dto.acoes_raw)
        url_inicial = URL(input_dto.url_inicial)
        
        return Fluxo(
            identificador=identificador,
            nome=input_dto.nome,
            descricao=input_dto.descricao,
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def _construir_acoes(self, acoes_raw: List[Dict]) -> Acoes:
        """Constrói uma coleção de ações."""
        acoes_lista = []
        for acao_dict in acoes_raw:
            acao = self._construir_acao(acao_dict)
            acoes_lista.append(acao)
        return Acoes(acoes_lista)
    
    def _construir_acao(self, acao_dict: Dict) -> Acao:
        """Constrói uma entidade Acao."""
        seletor = SeletorCSS(acao_dict['seletor'])
        tipo = TipoAcao(acao_dict['tipo'])
        
        url = self._extrair_url(acao_dict)
        timeout = self._extrair_timeout(acao_dict)
        variavel = acao_dict.get('variavel')
        metadados = acao_dict.get('metadados', {})
        
        return Acao(
            ordem=acao_dict['ordem'],
            tipo=tipo,
            seletor=seletor,
            descricao=acao_dict['descricao'],
            url=url,
            timeout=timeout,
            variavel=variavel,
            metadados=metadados
        )
    
    def _extrair_url(self, acao_dict: Dict) -> URL | None:
        """Extrai URL do dicionário da ação se presente."""
        if 'url' in acao_dict:
            return URL(acao_dict['url'])
        
        metadados = acao_dict.get('metadados', {})
        if 'url' in metadados:
            return URL(metadados['url'])
        
        return None
    
    def _extrair_timeout(self, acao_dict: Dict) -> Timeout | None:
        """Extrai Timeout do dicionário da ação se presente."""
        if 'timeout' in acao_dict:
            return Timeout(acao_dict['timeout'])
        
        metadados = acao_dict.get('metadados', {})
        if 'timeout' in metadados:
            return Timeout(metadados['timeout'])
        
        return None
    
    def _construir_output(self, fluxo: Fluxo) -> GravarFluxoOutput:
        """Constrói o DTO de output."""
        return GravarFluxoOutput(
            identificador=fluxo.identificador,
            nome=fluxo.nome,
            quantidade_acoes=fluxo.quantidade_acoes(),
            sucesso=True
        )

