"""Value Object: Configuração de armazenamento."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class StorageConfig:
    """Value Object que encapsula a configuração de armazenamento."""
    
    diretorio_base: Path
    
    def __post_init__(self) -> None:
        self._normalizar_diretorio()
        self._garantir_diretorio_existe()
    
    def _normalizar_diretorio(self) -> None:
        objeto_setattr = object.__setattr__
        objeto_setattr(self, 'diretorio_base', Path(self.diretorio_base))
    
    def _garantir_diretorio_existe(self) -> None:
        self.diretorio_base.mkdir(parents=True, exist_ok=True)
    
    def caminho_para(self, nome_arquivo: str) -> Path:
        """Retorna o caminho completo para um arquivo."""
        return self.diretorio_base / nome_arquivo

