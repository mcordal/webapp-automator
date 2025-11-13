"""Entidade: Ação de um fluxo."""

from dataclasses import dataclass, field
from enum import Enum
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from domain.value_objects.timeout import Timeout


class TipoAcao(Enum):
    """Tipos de ação possíveis."""
    NAVEGACAO = "navegacao"
    ENTRADA = "entrada"
    AGUARDAR = "aguardar"
    VALIDACAO = "validacao"


@dataclass(frozen=True)
class Acao:
    """Entidade que representa uma ação em um fluxo de automação."""
    
    ordem: int
    tipo: TipoAcao
    seletor: SeletorCSS
    descricao: str
    url: URL | None = None
    timeout: Timeout | None = None
    variavel: str | None = None
    metadados: dict = field(default_factory=dict)
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if self.ordem < 1:
            raise ValueError("Ordem da ação deve ser maior que zero")
        
        if not self.descricao or not self.descricao.strip():
            raise ValueError("Descrição da ação não pode ser vazia")
        
        if self.tipo == TipoAcao.NAVEGACAO and not self.url:
            raise ValueError("Ação de navegação requer URL")
    
    def eh_navegacao(self) -> bool:
        """Verifica se a ação é de navegação."""
        return self.tipo == TipoAcao.NAVEGACAO
    
    def eh_entrada(self) -> bool:
        """Verifica se a ação é de entrada de dados."""
        return self.tipo == TipoAcao.ENTRADA
    
    def eh_aguardar(self) -> bool:
        """Verifica se a ação é de aguardar."""
        return self.tipo == TipoAcao.AGUARDAR
    
    def eh_validacao(self) -> bool:
        """Verifica se a ação é de validação."""
        return self.tipo == TipoAcao.VALIDACAO

