import tkinter as tk
from tkinter import ttk, messagebox

from modelo import Equipamento
from dao import EquipamentoDAO, EquipamentoNaoEncontradoError


class AppManutencao:
    """Interface gráfica do Sistema de Controle de Manutenção Industrial."""

    def __init__(self, root, dao=None):
        self.root = root
        self.dao = dao or EquipamentoDAO()
        self.id_selecionado = None

        self.root.title("Sistemineitor de Controle de Manutenção Industrial")
        self.root.geometry("1050x650")
        self.root.minsize(900, 560)

        self._criar_interface()
        self.atualizar_tabela()

    def _criar_interface(self):
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass

        titulo = ttk.Label(
            self.root,
            text="Sistema de Controle de Manutenção Industrial",
            font=("Arial", 18, "bold")
        )
        titulo.pack(pady=(18, 4))

        subtitulo = ttk.Label(
            self.root,
            text="SCMI | Cadastro e gerenciamento de equipamentos",
            font=("Arial", 10)
        )
        subtitulo.pack(pady=(0, 14))

        formulario = ttk.LabelFrame(self.root, text="Dados do equipamento", padding=14)
        formulario.pack(fill="x", padx=20, pady=8)

        ttk.Label(formulario, text="Código de patrimônio:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_codigo = ttk.Entry(formulario, width=25)
        self.entry_codigo.grid(row=1, column=0, sticky="ew", padx=5, pady=5)

        ttk.Label(formulario, text="Nome:").grid(row=0, column=1, sticky="w", padx=5, pady=5)
        self.entry_nome = ttk.Entry(formulario, width=32)
        self.entry_nome.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

        ttk.Label(formulario, text="Setor:").grid(row=0, column=2, sticky="w", padx=5, pady=5)
        self.entry_setor = ttk.Entry(formulario, width=25)
        self.entry_setor.grid(row=1, column=2, sticky="ew", padx=5, pady=5)

        ttk.Label(formulario, text="Status:").grid(row=0, column=3, sticky="w", padx=5, pady=5)
        self.combo_status = ttk.Combobox(
            formulario,
            values=Equipamento.STATUS_VALIDOS,
            state="readonly",
            width=20
        )
        self.combo_status.grid(row=1, column=3, sticky="ew", padx=5, pady=5)
        self.combo_status.set("Operacional")

        for coluna in range(4):
            formulario.columnconfigure(coluna, weight=1)

        botoes = ttk.Frame(self.root)
        botoes.pack(fill="x", padx=20, pady=8)

        ttk.Button(botoes, text="Salvar", command=self.salvar).pack(side="left", padx=4)
        ttk.Button(botoes, text="Atualizar", command=self.atualizar).pack(side="left", padx=4)
        ttk.Button(botoes, text="Excluir", command=self.excluir).pack(side="left", padx=4)
        ttk.Button(botoes, text="Limpar", command=self.limpar).pack(side="left", padx=4)

        pesquisa = ttk.LabelFrame(self.root, text="Pesquisa", padding=10)
        pesquisa.pack(fill="x", padx=20, pady=8)

        ttk.Label(pesquisa, text="Pesquisar por código ou setor:").pack(side="left", padx=5)
        self.entry_pesquisa = ttk.Entry(pesquisa)
        self.entry_pesquisa.pack(side="left", fill="x", expand=True, padx=5)
        self.entry_pesquisa.bind("<KeyRelease>", lambda evento: self.atualizar_tabela())
        ttk.Button(pesquisa, text="Limpar pesquisa", command=self.limpar_pesquisa).pack(side="left", padx=5)

        area_tabela = ttk.Frame(self.root)
        area_tabela.pack(fill="both", expand=True, padx=20, pady=(5, 18))

        colunas = ("id", "codigo", "nome", "setor", "status")
        self.tabela = ttk.Treeview(area_tabela, columns=colunas, show="headings", height=12)

        configuracoes = {
            "id": ("ID", 55),
            "codigo": ("Código de patrimônio", 180),
            "nome": ("Nome", 270),
            "setor": ("Setor", 180),
            "status": ("Status", 180)
        }
        for coluna, (texto, largura) in configuracoes.items():
            self.tabela.heading(coluna, text=texto)
            self.tabela.column(coluna, width=largura, anchor="center")

        barra = ttk.Scrollbar(area_tabela, orient="vertical", command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=barra.set)
        self.tabela.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        self.tabela.bind("<<TreeviewSelect>>", self.selecionar_registro)

    def _obter_equipamento_do_formulario(self):
        return Equipamento(
            self.entry_codigo.get(),
            self.entry_nome.get(),
            self.entry_setor.get(),
            self.combo_status.get(),
            self.id_selecionado
        )

    def salvar(self):
        try:
            equipamento = self._obter_equipamento_do_formulario()
            self.dao.cadastrar(equipamento)
            messagebox.showinfo("Sucesso", "Equipamento cadastrado com sucesso!")
            self.limpar()
            self.atualizar_tabela()
        except ValueError as erro:
            messagebox.showwarning("Dados inválidos", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def atualizar(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Atenção", "Selecione um equipamento na tabela para atualizar.")
            return
        try:
            equipamento = self._obter_equipamento_do_formulario()
            self.dao.atualizar(equipamento)
            messagebox.showinfo("Sucesso", "Equipamento atualizado com sucesso!")
            self.limpar()
            self.atualizar_tabela()
        except ValueError as erro:
            messagebox.showwarning("Dados inválidos", str(erro))
        except EquipamentoNaoEncontradoError as erro:
            messagebox.showwarning("Não encontrado", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def excluir(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Atenção", "Selecione um equipamento na tabela para excluir.")
            return
        if not messagebox.askyesno("Confirmar exclusão", "Deseja realmente excluir este equipamento?"):
            return
        try:
            self.dao.excluir(self.id_selecionado)
            messagebox.showinfo("Sucesso", "Equipamento excluído com sucesso!")
            self.limpar()
            self.atualizar_tabela()
        except EquipamentoNaoEncontradoError as erro:
            messagebox.showwarning("Não encontrado", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def atualizar_tabela(self):
        try:
            for item in self.tabela.get_children():
                self.tabela.delete(item)
            registros = self.dao.listar_todos(self.entry_pesquisa.get())
            for registro in registros:
                self.tabela.insert(
                    "",
                    "end",
                    values=(
                        registro["id"],
                        registro["codigo_patrimonio"],
                        registro["nome"],
                        registro["setor"],
                        registro["status"]
                    )
                )
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def selecionar_registro(self, evento=None):
        selecao = self.tabela.selection()
        if not selecao:
            return
        valores = self.tabela.item(selecao[0], "values")
        self.id_selecionado = int(valores[0])

        self._definir_campo(self.entry_codigo, valores[1])
        self._definir_campo(self.entry_nome, valores[2])
        self._definir_campo(self.entry_setor, valores[3])
        self.combo_status.set(valores[4])

    @staticmethod
    def _definir_campo(campo, valor):
        campo.delete(0, tk.END)
        campo.insert(0, valor)

    def limpar(self):
        self.id_selecionado = None
        self.entry_codigo.delete(0, tk.END)
        self.entry_nome.delete(0, tk.END)
        self.entry_setor.delete(0, tk.END)
        self.combo_status.set("Operacional")
        for item in self.tabela.selection():
            self.tabela.selection_remove(item)
        self.entry_codigo.focus_set()

    def limpar_pesquisa(self):
        self.entry_pesquisa.delete(0, tk.END)
        self.atualizar_tabela()
