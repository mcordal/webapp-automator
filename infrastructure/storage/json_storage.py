"""Armazena e recupera dados em formato JSON com thread-safety."""

import json
import fcntl
from pathlib import Path
from typing import Any
from contextlib import contextmanager
from infrastructure.storage.storage_config import StorageConfig


class JsonStorage:
    """Classe para armazenar e recuperar dados em formato JSON."""
    
    def __init__(self, config: StorageConfig) -> None:
        self._config = config
    
    def ler(self, nome_arquivo: str) -> dict:
        """Lê dados de um arquivo JSON."""
        caminho = self._obter_caminho(nome_arquivo)
        
        if not self._arquivo_existe(caminho):
            return {}
        
        return self._ler_com_lock(caminho)
    
    def escrever(self, nome_arquivo: str, dados: dict) -> None:
        """Escreve dados em um arquivo JSON."""
        caminho = self._obter_caminho(nome_arquivo)
        self._escrever_com_lock(caminho, dados)
    
    def _obter_caminho(self, nome_arquivo: str) -> Path:
        """Obtém o caminho completo do arquivo."""
        return self._config.caminho_para(nome_arquivo)
    
    def _arquivo_existe(self, caminho: Path) -> bool:
        """Verifica se o arquivo existe."""
        return caminho.exists()
    
    def _ler_com_lock(self, caminho: Path) -> dict:
        """Lê arquivo com lock para thread-safety."""
        with self._lock_arquivo(caminho, 'r') as arquivo:
            return json.load(arquivo)
    
    def _escrever_com_lock(self, caminho: Path, dados: dict) -> None:
        """Escreve arquivo com lock para thread-safety."""
        with self._lock_arquivo(caminho, 'w') as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)
    
    @contextmanager
    def _lock_arquivo(self, caminho: Path, modo: str):
        """Context manager para lock de arquivo."""
        with open(caminho, modo, encoding='utf-8') as arquivo:
            fcntl.flock(arquivo.fileno(), fcntl.LOCK_EX)
            try:
                yield arquivo
            finally:
                fcntl.flock(arquivo.fileno(), fcntl.LOCK_UN)

