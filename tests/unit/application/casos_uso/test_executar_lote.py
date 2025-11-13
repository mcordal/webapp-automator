"""Testes para ExecutarLoteUseCase."""

from unittest.mock import Mock
from application.casos_uso.executar_lote import ExecutarLoteUseCase
from application.dtos.executar_lote_dto import ExecutarLoteInput
from application.dtos.executar_fluxo_dto import ExecutarFluxoOutput


class TestExecutarLoteUseCase:
    """Testes para ExecutarLoteUseCase."""
    
    def test_executar_lote_com_sucesso(self):
        """Deve executar lote com sucesso."""
        executar_fluxo_mock = Mock()
        output1 = ExecutarFluxoOutput(
            transacao_id="trans1",
            status="concluida",
            mensagens_capturadas=0,
            sucesso=True
        )
        output2 = ExecutarFluxoOutput(
            transacao_id="trans2",
            status="concluida",
            mensagens_capturadas=0,
            sucesso=True
        )
        executar_fluxo_mock.executar = Mock(side_effect=[output1, output2])
        
        use_case = ExecutarLoteUseCase(executar_fluxo_mock)
        
        input_dto = ExecutarLoteInput(
            identificador_fluxo="fluxo1",
            lote_valores=[
                {"nome": "João"},
                {"nome": "Maria"}
            ],
            headless=True
        )
        
        output = use_case.executar(input_dto)
        
        assert output.total == 2
        assert output.sucesso == 2
        assert output.erro == 0
        assert len(output.transacoes_ids) == 2
    
    def test_executar_lote_com_erros(self):
        """Deve executar lote com alguns erros."""
        executar_fluxo_mock = Mock()
        output1 = ExecutarFluxoOutput(
            transacao_id="trans1",
            status="concluida",
            mensagens_capturadas=0,
            sucesso=True
        )
        output2 = ExecutarFluxoOutput(
            transacao_id="",
            status="erro",
            mensagens_capturadas=0,
            sucesso=False
        )
        executar_fluxo_mock.executar = Mock(side_effect=[output1, output2, Exception()])
        
        use_case = ExecutarLoteUseCase(executar_fluxo_mock)
        
        input_dto = ExecutarLoteInput(
            identificador_fluxo="fluxo1",
            lote_valores=[
                {"nome": "João"},
                {"nome": "Maria"},
                {"nome": "Pedro"}
            ],
            headless=True
        )
        
        output = use_case.executar(input_dto)
        
        assert output.total == 3
        assert output.sucesso == 1
        assert output.erro == 2

