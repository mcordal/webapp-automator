"""Configuração da aplicação Flask."""

import os
import socket
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    """Configuração da aplicação."""
    
    debug: bool
    host: str
    port: int
    storage_dir: Path
    cors_enabled: bool
    
    def __post_init__(self) -> None:
        object.__setattr__(self, 'storage_dir', Path(self.storage_dir))
    
    @staticmethod
    def _porta_disponivel(porta: int) -> bool:
        """Verifica se uma porta está disponível."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('', porta))
                return True
            except OSError:
                return False
    
    @staticmethod
    def _encontrar_porta_disponivel(porta_inicial: int = 5001, max_tentativas: int = 10) -> int:
        """Encontra uma porta disponível começando da porta inicial."""
        porta = porta_inicial
        tentativas = 0
        
        while tentativas < max_tentativas:
            if AppConfig._porta_disponivel(porta):
                return porta
            porta += 1
            tentativas += 1
        
        raise RuntimeError(f"Não foi possível encontrar porta disponível após {max_tentativas} tentativas")
    
    @staticmethod
    def _obter_porta_do_ambiente(porta_padrao: int) -> int:
        """Obtém porta da variável de ambiente ou usa padrão."""
        porta_env = os.getenv('SMAW_PORT')
        if porta_env:
            try:
                return int(porta_env)
            except ValueError:
                pass
        
        if AppConfig._porta_disponivel(porta_padrao):
            return porta_padrao
        
        return AppConfig._encontrar_porta_disponivel(porta_padrao + 1)
    
    @staticmethod
    def desenvolvimento() -> 'AppConfig':
        """Configuração para desenvolvimento."""
        porta = AppConfig._obter_porta_do_ambiente(5001)
        
        return AppConfig(
            debug=True,
            host='localhost',
            port=porta,
            storage_dir=Path('.'),
            cors_enabled=True
        )
    
    @staticmethod
    def producao() -> 'AppConfig':
        """Configuração para produção."""
        porta_env = os.getenv('SMAW_PORT', '5000')
        try:
            porta = int(porta_env)
        except ValueError:
            porta = 5000
        
        return AppConfig(
            debug=False,
            host='0.0.0.0',
            port=porta,
            storage_dir=Path('/var/data/webapp-automator'),
            cors_enabled=False
        )

