"""Exceções específicas de repositório."""


class RepositoryError(Exception):
    """Erro base de repositório."""
    pass


class EntidadeNaoEncontradaError(RepositoryError):
    """Entidade não foi encontrada."""
    
    def __init__(self, tipo_entidade: str, identificador: str) -> None:
        mensagem = f"{tipo_entidade} com ID '{identificador}' não encontrado"
        super().__init__(mensagem)
        self.tipo_entidade = tipo_entidade
        self.identificador = identificador


class EntidadeDuplicadaError(RepositoryError):
    """Tentativa de criar entidade com ID duplicado."""
    
    def __init__(self, tipo_entidade: str, identificador: str) -> None:
        mensagem = f"{tipo_entidade} com ID '{identificador}' já existe"
        super().__init__(mensagem)
        self.tipo_entidade = tipo_entidade
        self.identificador = identificador


class ErroLeituraError(RepositoryError):
    """Erro ao ler dados do storage."""
    pass


class ErroEscritaError(RepositoryError):
    """Erro ao escrever dados no storage."""
    pass

