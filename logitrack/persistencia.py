import json
import sqlite3
from contextlib import closing


class RepositorioSQLite:
    """Cada operação confirma sua transação e fecha a conexão ao arquivo."""

    def __init__(self, caminho):
        self.caminho = caminho
        with closing(sqlite3.connect(caminho)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS entregas (
                chave TEXT PRIMARY KEY, registro TEXT NOT NULL,
                centavos INTEGER NOT NULL)""")

    def adicionar(self, registro):
        with closing(sqlite3.connect(self.caminho)) as db, db:
            db.execute("INSERT INTO entregas VALUES (?, ?, ?)", (
                json.dumps(registro["id"]), json.dumps(registro),
                round(registro["total"] * 100),
            ))

    def listar(self):
        with closing(sqlite3.connect(self.caminho)) as db:
            return [json.loads(r[0]) for r in db.execute(
                "SELECT registro FROM entregas ORDER BY rowid"
            )]

    def buscar(self, id_pedido):
        with closing(sqlite3.connect(self.caminho)) as db:
            linha = db.execute("SELECT registro FROM entregas WHERE chave=?",
                               (json.dumps(id_pedido),)).fetchone()
        return json.loads(linha[0]) if linha else None

    def atualizar_status(self, id_pedido, status):
        with closing(sqlite3.connect(self.caminho)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            chave = json.dumps(id_pedido)
            linha = db.execute("SELECT registro FROM entregas WHERE chave=?",
                               (chave,)).fetchone()
            if linha is None:
                return False
            registro = json.loads(linha[0])
            if registro["status"] == "ENTREGUE" and status == "CANCELADO":
                return False
            registro["status"] = status
            db.execute("UPDATE entregas SET registro=? WHERE chave=?",
                       (json.dumps(registro), chave))
            return True

    def faturamento(self):
        with closing(sqlite3.connect(self.caminho)) as db:
            total, = db.execute(
                "SELECT COALESCE(SUM(centavos), 0) FROM entregas"
            ).fetchone()
            return total / 100
