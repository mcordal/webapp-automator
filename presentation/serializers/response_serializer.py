"""Serializer: Converte DTOs de saída em respostas HTTP JSON."""

from flask import jsonify


class ResponseSerializer:
    """Serializer: Converte DTOs de saída em respostas HTTP JSON."""
    
    @staticmethod
    def serializar_gravar_fluxo_output(output):
        """Serializa output de gravar fluxo."""
        return jsonify({
            'sucesso': output.sucesso,
            'identificador': output.identificador,
            'nome': output.nome,
            'quantidade_acoes': output.quantidade_acoes
        }), 201
    
    @staticmethod
    def serializar_executar_fluxo_output(output):
        """Serializa output de executar fluxo."""
        return jsonify({
            'sucesso': output.sucesso,
            'transacao_id': output.transacao_id,
            'status': output.status,
            'mensagens_capturadas': output.mensagens_capturadas
        }), 200
    
    @staticmethod
    def serializar_executar_lote_output(output):
        """Serializa output de executar lote."""
        return jsonify({
            'total': output.total,
            'sucesso': output.sucesso,
            'erro': output.erro,
            'transacoes_ids': output.transacoes_ids
        }), 200
    
    @staticmethod
    def serializar_listar_fluxos_output(output):
        """Serializa output de listar fluxos."""
        return jsonify({
            'fluxos': [
                {
                    'identificador': f.identificador,
                    'nome': f.nome,
                    'descricao': f.descricao,
                    'quantidade_acoes': f.quantidade_acoes
                }
                for f in output.fluxos
            ],
            'total': output.total
        }), 200
    
    @staticmethod
    def serializar_obter_fluxo_output(output):
        """Serializa output de obter fluxo."""
        return jsonify({
            'identificador': output.identificador,
            'nome': output.nome,
            'descricao': output.descricao,
            'url_inicial': output.url_inicial,
            'acoes': output.acoes
        }), 200
    
    @staticmethod
    def serializar_listar_transacoes_output(output):
        """Serializa output de listar transações."""
        return jsonify({
            'transacoes': [
                {
                    'identificador': t.identificador,
                    'fluxo_identificador': t.fluxo_identificador,
                    'status': t.status,
                    'sucesso': t.sucesso,
                    'timestamp_inicio': t.timestamp_inicio,
                    'timestamp_fim': t.timestamp_fim
                }
                for t in output.transacoes
            ],
            'total': output.total
        }), 200
    
    @staticmethod
    def serializar_obter_transacao_output(output):
        """Serializa output de obter transação."""
        return jsonify({
            'identificador': output.identificador,
            'fluxo_identificador': output.fluxo_identificador,
            'fluxo_nome': output.fluxo_nome,
            'dados_entrada': output.dados_entrada,
            'status': output.status,
            'sucesso': output.sucesso,
            'mensagens': output.mensagens,
            'timestamp_inicio': output.timestamp_inicio,
            'timestamp_fim': output.timestamp_fim
        }), 200
    
    @staticmethod
    def serializar_erro(erro: Exception, status_code: int):
        """Serializa erro em resposta JSON."""
        return jsonify({
            'erro': True,
            'mensagem': str(erro),
            'tipo': type(erro).__name__
        }), status_code

