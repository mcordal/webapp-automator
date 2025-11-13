"""Exceções da camada de aplicação."""


class ApplicationError(Exception):
    """Erro base da camada de aplicação."""
    pass


class FluxoJaExisteError(ApplicationError):
    """Tentativa de criar fluxo com identificador duplicado."""
    
    def __init__(self, identificador: str) -> None:
        mensagem = f"Fluxo '{identificador}' já existe"
        super().__init__(mensagem)
        self.identificador = identificador


class ValoresInvalidosError(ApplicationError):
    """Valores fornecidos são inválidos para o fluxo."""
    
    def __init__(self, mensagem: str) -> None:
        super().__init__(mensagem)


class ExecutorNaoInicializadoError(ApplicationError):
    """Tentativa de usar executor antes de inicializar."""
    pass

