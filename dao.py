import sqlite3
from conexao import ConexaoDB


class EquipamentoNaoEncontradoError(Exception):
    """Disparada quando um equipamento não é encontrado."""


class EquipamentoDAO:
    """Executa operações CRUD e concentra o acesso aos dados."""

    def __init__(self, conexao_db=None):
        self.conexao_db = conexao_db or ConexaoDB()

    def cadastrar(self, equipamento):
        conexao = None
        cursor = None
        try:
            conexao = self.conexao_db.conectar()
            cursor = conexao.cursor()
            cursor.execute("""
                INSERT INTO equipamentos
                    (codigo_patrimonio, nome, setor, status)
                VALUES (?, ?, ?, ?)
            """, (
                equipamento.codigo_patrimonio,
                equipamento.nome,
                equipamento.setor,
                equipamento.status
            ))
            conexao.commit()
            equipamento.id = cursor.lastrowid
            return equipamento.id
        except sqlite3.IntegrityError as erro:
            if conexao:
                conexao.rollback()
            if "UNIQUE" in str(erro).upper():
                raise ValueError("Já existe um equipamento com esse código de patrimônio.") from erro
            raise ValueError(f"Não foi possível cadastrar: {erro}") from erro
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise RuntimeError(f"Erro no banco de dados: {erro}") from erro
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def listar_todos(self, filtro=""):
        conexao = None
        cursor = None
        try:
            conexao = self.conexao_db.conectar()
            cursor = conexao.cursor()
            filtro = filtro.strip()
            if filtro:
                termo = f"%{filtro}%"
                cursor.execute("""
                    SELECT * FROM equipamentos
                    WHERE codigo_patrimonio LIKE ? OR setor LIKE ?
                    ORDER BY id DESC
                """, (termo, termo))
            else:
                cursor.execute("SELECT * FROM equipamentos ORDER BY id DESC")
            return [dict(linha) for linha in cursor.fetchall()]
        except sqlite3.Error as erro:
            raise RuntimeError(f"Erro ao listar equipamentos: {erro}") from erro
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def buscar_por_codigo(self, codigo):
        conexao = None
        cursor = None
        try:
            conexao = self.conexao_db.conectar()
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT * FROM equipamentos WHERE codigo_patrimonio = ?",
                (codigo.strip().upper(),)
            )
            linha = cursor.fetchone()
            if not linha:
                raise EquipamentoNaoEncontradoError(
                    f"Nenhum equipamento encontrado com o código {codigo}."
                )
            return dict(linha)
        except sqlite3.Error as erro:
            raise RuntimeError(f"Erro ao buscar equipamento: {erro}") from erro
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def atualizar(self, equipamento):
        conexao = None
        cursor = None
        try:
            conexao = self.conexao_db.conectar()
            cursor = conexao.cursor()
            cursor.execute("""
                UPDATE equipamentos
                SET codigo_patrimonio = ?, nome = ?, setor = ?, status = ?
                WHERE id = ?
            """, (
                equipamento.codigo_patrimonio,
                equipamento.nome,
                equipamento.setor,
                equipamento.status,
                equipamento.id
            ))
            if cursor.rowcount == 0:
                raise EquipamentoNaoEncontradoError(
                    "O equipamento selecionado não foi encontrado."
                )
            conexao.commit()
        except sqlite3.IntegrityError as erro:
            if conexao:
                conexao.rollback()
            if "UNIQUE" in str(erro).upper():
                raise ValueError("Já existe outro equipamento com esse código de patrimônio.") from erro
            raise ValueError(f"Não foi possível atualizar: {erro}") from erro
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise RuntimeError(f"Erro ao atualizar equipamento: {erro}") from erro
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def excluir(self, id):
        conexao = None
        cursor = None
        try:
            conexao = self.conexao_db.conectar()
            cursor = conexao.cursor()
            cursor.execute("DELETE FROM equipamentos WHERE id = ?", (id,))
            if cursor.rowcount == 0:
                raise EquipamentoNaoEncontradoError(
                    "O equipamento selecionado não foi encontrado."
                )
            conexao.commit()
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise RuntimeError(f"Erro ao excluir equipamento: {erro}") from erro
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()
