from typing import Protocol


class RepositorioEntregas(Protocol):
    def adicionar(self, registro: dict) -> None: ...

    def listar(self) -> list: ...

    def buscar(self, id_pedido) -> dict | None: ...

    def atualizar_status(self, id_pedido, status: str) -> bool | None: ...


class RepositorioMemoria:
    def __init__(self, entregas=None):
        self.entregas = [] if entregas is None else entregas

    def adicionar(self, registro):
        self.entregas.append(registro)

    def listar(self):
        return list(self.entregas)

    def buscar(self, id_pedido):
        return next((e for e in self.entregas if e["id"] == id_pedido), None)

    def atualizar_status(self, id_pedido, status):
        self.buscar(id_pedido)["status"] = status
