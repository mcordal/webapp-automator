"""Value Object: Mensagem de validação."""

from dataclasses import dataclass
from enum import Enum


class TipoMensagem(Enum):
    """Tipos de mensagem possíveis."""
    SUCESSO = "sucesso"
    ERRO = "erro"
    AVISO = "aviso"


@dataclass(frozen=True)
class Mensagem:
    """Value Object que encapsula uma mensagem de validação."""
    
    texto: str
    tipo: TipoMensagem
    
    def __post_init__(self) -> None:
        self._validar()
    
    def _validar(self) -> None:
        if not self.texto or not self.texto.strip():
            raise ValueError("Mensagem não pode ser vazia")
    
    def eh_sucesso(self) -> bool:
        """Verifica se a mensagem é de sucesso."""
        return self.tipo == TipoMensagem.SUCESSO
    
    def eh_erro(self) -> bool:
        """Verifica se a mensagem é de erro."""
        return self.tipo == TipoMensagem.ERRO
    
    def eh_aviso(self) -> bool:
        """Verifica se a mensagem é de aviso."""
        return self.tipo == TipoMensagem.AVISO

