"""Testes para StorageConfig."""

import pytest
import tempfile
from pathlib import Path
from infrastructure.storage.storage_config import StorageConfig


class TestStorageConfig:
    """Testes para o Value Object StorageConfig."""
    
    def test_criar_config_com_diretorio_existente(self):
        """Deve criar config e garantir que diretório existe."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            assert config.diretorio_base.exists()
    
    def test_criar_config_com_diretorio_inexistente(self):
        """Deve criar diretório se não existir."""
        with tempfile.TemporaryDirectory() as tmpdir:
            novo_dir = Path(tmpdir) / "novo"
            config = StorageConfig(novo_dir)
            assert config.diretorio_base.exists()
    
    def test_caminho_para_arquivo(self):
        """Deve retornar caminho completo para arquivo."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            caminho = config.caminho_para("teste.json")
            assert caminho == Path(tmpdir) / "teste.json"
    
    def test_config_imutavel(self):
        """Config deve ser imutável (frozen dataclass)."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            with pytest.raises(Exception):
                config.diretorio_base = Path("/outro")

