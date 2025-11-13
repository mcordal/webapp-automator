"""Serializer para entidade Fluxo."""

from domain.entities.fluxo import Fluxo
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.value_objects.timeout import Timeout


class FluxoSerializer:
    """Classe responsável por serializar e deserializar Fluxos."""
    
    def to_dict(self, fluxo: Fluxo) -> dict:
        """Converte um Fluxo para dicionário."""
        return {
            'identificador': fluxo.identificador,
            'nome': fluxo.nome,
            'descricao': fluxo.descricao,
            'url_inicial': str(fluxo.url_inicial),
            'acoes': self._serializar_acoes(fluxo.acoes)
        }
    
    def from_dict(self, dados: dict) -> Fluxo:
        """Converte um dicionário para Fluxo."""
        acoes = self._deserializar_acoes(dados['acoes'])
        url_inicial = URL(dados.get('url_inicial', ''))
        descricao = dados.get('descricao', '')
        return Fluxo(
            identificador=dados['identificador'],
            nome=dados['nome'],
            descricao=descricao,
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def _serializar_acoes(self, acoes: Acoes) -> list[dict]:
        """Serializa uma coleção de ações."""
        return [self._serializar_acao(acao) for acao in acoes]
    
    def _deserializar_acoes(self, dados_acoes: list[dict]) -> Acoes:
        """Deserializa uma lista de ações."""
        acoes = [self._deserializar_acao(dados) for dados in dados_acoes]
        return Acoes(acoes)
    
    def _serializar_acao(self, acao: Acao) -> dict:
        """Serializa uma ação."""
        resultado = {
            'ordem': acao.ordem,
            'tipo': acao.tipo.value,
            'seletor': str(acao.seletor),
            'descricao': acao.descricao
        }
        
        if acao.url:
            resultado['url'] = str(acao.url)
        
        if acao.timeout:
            resultado['timeout'] = acao.timeout.milissegundos
        
        if acao.variavel:
            resultado['variavel'] = acao.variavel
        
        if acao.metadados:
            resultado['metadados'] = acao.metadados
        
        return resultado
    
    def _deserializar_acao(self, dados: dict) -> Acao:
        """Deserializa uma ação."""
        seletor = SeletorCSS(dados['seletor'])
        tipo = TipoAcao(dados['tipo'])
        
        url = self._deserializar_url(dados)
        timeout = self._deserializar_timeout(dados)
        variavel = dados.get('variavel')
        metadados = dados.get('metadados', {})
        
        return Acao(
            ordem=dados['ordem'],
            tipo=tipo,
            seletor=seletor,
            descricao=dados['descricao'],
            url=url,
            timeout=timeout,
            variavel=variavel,
            metadados=metadados
        )
    
    def _deserializar_url(self, dados: dict) -> URL | None:
        """Deserializa URL se presente."""
        if 'url' not in dados:
            return None
        
        return URL(dados['url'])
    
    def _deserializar_timeout(self, dados: dict) -> Timeout | None:
        """Deserializa Timeout se presente."""
        if 'timeout' not in dados:
            return None
        
        return Timeout(dados['timeout'])

