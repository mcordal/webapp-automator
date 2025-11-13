"""Testes para JsonStorage."""

import json
import tempfile
from pathlib import Path
from infrastructure.storage.storage_config import StorageConfig
from infrastructure.storage.json_storage import JsonStorage


class TestJsonStorage:
    """Testes para JsonStorage."""
    
    def test_ler_arquivo_inexistente_retorna_dict_vazio(self):
        """Deve retornar dict vazio se arquivo não existe."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            storage = JsonStorage(config)
            resultado = storage.ler("inexistente.json")
            assert resultado == {}
    
    def test_ler_arquivo_existente(self):
        """Deve ler dados de arquivo existente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            storage = JsonStorage(config)
            
            dados_esperados = {"chave": "valor"}
            caminho = config.caminho_para("teste.json")
            with open(caminho, 'w', encoding='utf-8') as f:
                json.dump(dados_esperados, f)
            
            resultado = storage.ler("teste.json")
            assert resultado == dados_esperados
    
    def test_escrever_arquivo(self):
        """Deve escrever dados em arquivo."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            storage = JsonStorage(config)
            
            dados = {"chave": "valor", "numero": 42}
            storage.escrever("teste.json", dados)
            
            caminho = config.caminho_para("teste.json")
            assert caminho.exists()
            
            with open(caminho, 'r', encoding='utf-8') as f:
                resultado = json.load(f)
            
            assert resultado == dados
    
    def test_escrever_e_ler_arquivo_complexo(self):
        """Deve escrever e ler estrutura complexa."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = StorageConfig(Path(tmpdir))
            storage = JsonStorage(config)
            
            dados = {
                "fluxo1": {
                    "nome": "Teste",
                    "acoes": [{"ordem": 1, "tipo": "entrada"}]
                }
            }
            
            storage.escrever("teste.json", dados)
            resultado = storage.ler("teste.json")
            
            assert resultado == dados

