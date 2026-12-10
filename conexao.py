import sqlite3
import os


class ErroConexaoDB(Exception):
    """Erro relacionado à abertura ou utilização do banco de dados."""


class ConexaoDB:
    """Gerencia exclusivamente as conexões com o banco SQLite."""

    def __init__(self, caminho=None):
        pasta = os.path.dirname(os.path.abspath(__file__))
        self.caminho = caminho or os.path.join(pasta, "database", "manutencao.db")

    def conectar(self):
        try:
            os.makedirs(os.path.dirname(self.caminho), exist_ok=True)
            conexao = sqlite3.connect(self.caminho)
            conexao.row_factory = sqlite3.Row
            conexao.execute("PRAGMA foreign_keys = ON")
            return conexao
        except sqlite3.Error as erro:
            raise ErroConexaoDB(f"Não foi possível conectar ao banco de dados: {erro}") from erro

    def criar_tabela(self):
        conexao = None
        cursor = None
        try:
            conexao = self.conectar()
            cursor = conexao.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS equipamentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo_patrimonio TEXT NOT NULL UNIQUE,
                    nome TEXT NOT NULL,
                    setor TEXT NOT NULL,
                    status TEXT NOT NULL
                        CHECK (status IN ('Operacional', 'Em Manutenção', 'Inativo'))
                )
            """)
            conexao.commit()
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise ErroConexaoDB(f"Erro ao criar a tabela: {erro}") from erro
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()
