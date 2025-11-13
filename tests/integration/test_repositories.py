"""Testes de integração para Repositories."""

import tempfile
import pytest
from pathlib import Path
from domain.entities.fluxo import Fluxo
from domain.entities.transacao import Transacao
from domain.entities.acao import Acao, TipoAcao
from domain.collections.acoes import Acoes
from domain.entities.resultado_execucao import ResultadoExecucao
from domain.collections.mensagens import Mensagens
from domain.value_objects.seletor_css import SeletorCSS
from domain.value_objects.url import URL
from infrastructure.storage.storage_config import StorageConfig
from infrastructure.storage.json_storage import JsonStorage
from infrastructure.serialization.fluxo_serializer import FluxoSerializer
from infrastructure.serialization.transacao_serializer import TransacaoSerializer
from infrastructure.repositories.fluxo_repository import FluxoRepositoryJson
from infrastructure.repositories.transacao_repository import TransacaoRepositoryJson
from infrastructure.repositories.repository_errors import (
    EntidadeNaoEncontradaError,
    EntidadeDuplicadaError
)


class TestFluxoRepositoryIntegracao:
    """Testes de integração para FluxoRepository."""
    
    def _criar_repositorio(self, tmpdir: Path):
        """Helper para criar repositório de teste."""
        config = StorageConfig(tmpdir)
        storage = JsonStorage(config)
        serializer = FluxoSerializer()
        return FluxoRepositoryJson(storage, serializer)
    
    def _criar_fluxo_teste(self, identificador: str = "fluxo1") -> Fluxo:
        """Helper para criar fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador=identificador,
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def test_salvar_fluxo(self):
        """Deve salvar um fluxo no storage."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            fluxo = self._criar_fluxo_teste()
            
            repositorio.salvar(fluxo)
            
            assert repositorio.existe("fluxo1")
    
    def test_buscar_fluxo_existente(self):
        """Deve buscar um fluxo existente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            fluxo_original = self._criar_fluxo_teste()
            
            repositorio.salvar(fluxo_original)
            fluxo_encontrado = repositorio.buscar_por_id("fluxo1")
            
            assert fluxo_encontrado is not None
            assert fluxo_encontrado.identificador == "fluxo1"
            assert fluxo_encontrado.nome == "Fluxo Teste"
    
    def test_buscar_fluxo_inexistente_retorna_none(self):
        """Deve retornar None para fluxo inexistente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            resultado = repositorio.buscar_por_id("inexistente")
            
            assert resultado is None
    
    def test_listar_todos_fluxos(self):
        """Deve listar todos os fluxos."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            fluxo1 = self._criar_fluxo_teste("fluxo1")
            fluxo2 = self._criar_fluxo_teste("fluxo2")
            
            repositorio.salvar(fluxo1)
            repositorio.salvar(fluxo2)
            
            todos = repositorio.listar_todos()
            assert todos.quantidade() == 2
    
    def test_remover_fluxo(self):
        """Deve remover um fluxo."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            fluxo = self._criar_fluxo_teste()
            
            repositorio.salvar(fluxo)
            assert repositorio.existe("fluxo1")
            
            repositorio.remover("fluxo1")
            assert not repositorio.existe("fluxo1")
    
    def test_remover_fluxo_inexistente_levanta_excecao(self):
        """Deve levantar exceção ao remover fluxo inexistente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            
            with pytest.raises(EntidadeNaoEncontradaError):
                repositorio.remover("inexistente")
    
    def test_salvar_fluxo_duplicado_levanta_excecao(self):
        """Deve levantar exceção ao salvar fluxo duplicado."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            fluxo = self._criar_fluxo_teste()
            
            repositorio.salvar(fluxo)
            
            with pytest.raises(EntidadeDuplicadaError):
                repositorio.salvar(fluxo)


class TestTransacaoRepositoryIntegracao:
    """Testes de integração para TransacaoRepository."""
    
    def _criar_repositorio(self, tmpdir: Path):
        """Helper para criar repositório de teste."""
        config = StorageConfig(tmpdir)
        storage = JsonStorage(config)
        serializer = TransacaoSerializer()
        return TransacaoRepositoryJson(storage, serializer)
    
    def _criar_fluxo_teste(self) -> Fluxo:
        """Helper para criar fluxo de teste."""
        seletor = SeletorCSS("#botao")
        acao = Acao(
            ordem=1,
            tipo=TipoAcao.ENTRADA,
            seletor=seletor,
            descricao="Teste"
        )
        acoes = Acoes([acao])
        url_inicial = URL("https://example.com")
        return Fluxo(
            identificador="fluxo1",
            nome="Fluxo Teste",
            descricao="Descrição do fluxo",
            url_inicial=url_inicial,
            acoes=acoes
        )
    
    def _criar_transacao_teste(self, identificador: str = "trans1") -> Transacao:
        """Helper para criar transação de teste."""
        fluxo = self._criar_fluxo_teste()
        return Transacao(
            identificador=identificador,
            fluxo=fluxo,
            dados_entrada={"nome": "João"}
        )
    
    def test_salvar_transacao(self):
        """Deve salvar uma transação no storage."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            transacao = self._criar_transacao_teste()
            
            repositorio.salvar(transacao)
            
            assert repositorio.existe("trans1")
    
    def test_buscar_transacao_existente(self):
        """Deve buscar uma transação existente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            transacao_original = self._criar_transacao_teste()
            
            repositorio.salvar(transacao_original)
            transacao_encontrada = repositorio.buscar_por_id("trans1")
            
            assert transacao_encontrada is not None
            assert transacao_encontrada.identificador == "trans1"
            assert transacao_encontrada.dados_entrada == {"nome": "João"}
    
    def test_buscar_transacao_inexistente_retorna_none(self):
        """Deve retornar None para transação inexistente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            resultado = repositorio.buscar_por_id("inexistente")
            
            assert resultado is None
    
    def test_listar_todas_transacoes(self):
        """Deve listar todas as transações."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            transacao1 = self._criar_transacao_teste("trans1")
            transacao2 = self._criar_transacao_teste("trans2")
            
            repositorio.salvar(transacao1)
            repositorio.salvar(transacao2)
            
            todas = repositorio.listar_todas()
            assert todas.quantidade() == 2
    
    def test_remover_transacao(self):
        """Deve remover uma transação."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            transacao = self._criar_transacao_teste()
            
            repositorio.salvar(transacao)
            assert repositorio.existe("trans1")
            
            repositorio.remover("trans1")
            assert not repositorio.existe("trans1")
    
    def test_remover_transacao_inexistente_levanta_excecao(self):
        """Deve levantar exceção ao remover transação inexistente."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            
            with pytest.raises(EntidadeNaoEncontradaError):
                repositorio.remover("inexistente")
    
    def test_salvar_transacao_duplicada_levanta_excecao(self):
        """Deve levantar exceção ao salvar transação duplicada."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            transacao = self._criar_transacao_teste()
            
            repositorio.salvar(transacao)
            
            with pytest.raises(EntidadeDuplicadaError):
                repositorio.salvar(transacao)
    
    def test_salvar_transacao_com_resultado(self):
        """Deve salvar transação com resultado de execução."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repositorio = self._criar_repositorio(Path(tmpdir))
            transacao = self._criar_transacao_teste()
            transacao.iniciar()
            resultado = ResultadoExecucao.sucesso()
            transacao.concluir_com_sucesso(resultado)
            
            repositorio.salvar(transacao)
            
            transacao_restaurada = repositorio.buscar_por_id("trans1")
            assert transacao_restaurada is not None
            assert transacao_restaurada.foi_sucesso()

