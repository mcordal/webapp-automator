"""Value Object: Configuração do Playwright."""

from dataclasses import dataclass
from domain.value_objects.timeout import Timeout


@dataclass(frozen=True)
class ConfiguracaoPlaywright:
    """Value Object que encapsula a configuração do Playwright."""
    
    headless: bool
    slow_mo: int
    timeout_padrao: Timeout
    
    def __post_init__(self) -> None:
        self._validar_slow_mo()
    
    def _validar_slow_mo(self) -> None:
        if self.slow_mo < 0:
            raise ValueError("slow_mo não pode ser negativo")
        
        if self.slow_mo > 10000:
            raise ValueError("slow_mo muito alto (máx 10s)")
    
    @staticmethod
    def padrao() -> 'ConfiguracaoPlaywright':
        """Configuração padrão (headless, rápido)."""
        return ConfiguracaoPlaywright(
            headless=True,
            slow_mo=0,
            timeout_padrao=Timeout(30000)
        )
    
    @staticmethod
    def debug() -> 'ConfiguracaoPlaywright':
        """Configuração para debug (browser visível, lento)."""
        return ConfiguracaoPlaywright(
            headless=False,
            slow_mo=500,
            timeout_padrao=Timeout(60000)
        )

