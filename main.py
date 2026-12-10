import tkinter as tk
from tkinter import messagebox

from conexao import ConexaoDB, ErroConexaoDB
from interface import AppManutencao


def main():
    try:
        banco = ConexaoDB()
        banco.criar_tabela()

        janela = tk.Tk()
        AppManutencao(janela)
        janela.mainloop()

    except ErroConexaoDB as erro:
        messagebox.showerror("Erro de banco de dados", str(erro))
    except tk.TclError as erro:
        messagebox.showerror("Erro na interface", f"Não foi possível iniciar o Tkinter: {erro}")
    except Exception as erro:
        messagebox.showerror("Erro inesperado", str(erro))


if __name__ == "__main__":
    main()
