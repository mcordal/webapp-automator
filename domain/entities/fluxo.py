"""Entidade: Fluxo de automação."""

from dataclasses import dataclass
from domain.collections.acoes import Acoes
from domain.value_objects.url import URL


@dataclass(frozen=True)
class Fluxo:
    """Entidade que representa um fluxo de automação completo."""
    
    identificador: str
    nome: str
    descricao: str
    url_inicial: URL
    acoes: Acoes
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.identificador or not self.identificador.strip():
            raise ValueError("Identificador do fluxo não pode ser vazio")
        
        if not self.nome or not self.nome.strip():
            raise ValueError("Nome do fluxo não pode ser vazio")
        
        if not self.descricao or not self.descricao.strip():
            raise ValueError("Descrição do fluxo não pode ser vazia")
        
        if self.acoes.quantidade() == 0:
            raise ValueError("Fluxo deve ter pelo menos uma ação")
    
    def quantidade_acoes(self) -> int:
        """Retorna a quantidade de ações do fluxo."""
        return self.acoes.quantidade()

