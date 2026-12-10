import re


class Equipamento:
    """Entidade que representa um equipamento industrial."""

    STATUS_VALIDOS = ("Operacional", "Em Manutenção", "Inativo")

    def __init__(self, codigo_patrimonio, nome, setor, status, id=None):
        self.id = id
        self.codigo_patrimonio = codigo_patrimonio
        self.nome = nome
        self.setor = setor
        self.status = status

    @property
    def codigo_patrimonio(self):
        return self._codigo_patrimonio

    @codigo_patrimonio.setter
    def codigo_patrimonio(self, valor):
        valor = str(valor).strip().upper()
        if not valor:
            raise ValueError("O código de patrimônio é obrigatório.")
        if not re.fullmatch(r"[A-Z0-9-]+", valor):
            raise ValueError("O código deve conter apenas letras, números e hífen.")
        self._codigo_patrimonio = valor

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("O nome do equipamento é obrigatório.")
        self._nome = valor

    @property
    def setor(self):
        return self._setor

    @setor.setter
    def setor(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("O setor é obrigatório.")
        self._setor = valor

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, valor):
        valor = str(valor).strip()
        if valor not in self.STATUS_VALIDOS:
            raise ValueError("Selecione um status válido.")
        self._status = valor
