import tkinter as tk
from tkinter import ttk

def abrir_tela_autores(janela):
    tela = tk.Toplevel(janela)
    tela.title("Cadastro de Autores")
    tela.geometry("1200x600")
    tela.minsize(1200, 600)
    tela.resizable(False, False)

    titulo = tk.Label(tela, text="Cadastramento de Autores", font=("Arial", 15))
    titulo.pack()

    freme_dados = tk.Frame(tela, padx=30, pady=20)
    freme_dados.pack(side="left", expand=True)

    nome_autor = tk.Label(freme_dados,text="Nome:")
    nome_autor.grid(row=0, column=0, sticky="w")

    nome = tk.Entry(freme_dados, width=50)
    nome.grid(row=1, column=0, pady=(5, 35))

    nacionalidade_autor = tk.Label(freme_dados, text="Nacionalidade:")
    nacionalidade_autor.grid(row=2, column=0, sticky="w")

    nacionalidade = tk.Entry(freme_dados, width=50)
    nacionalidade.grid(row=3, column=0, pady=(5, 35))

    nascimento_autor = tk.Label(freme_dados, text="Nascimento:")
    nascimento_autor.grid(row=4, column=0, sticky="w")

    nascimento = tk.Entry(freme_dados, width=50)
    nascimento.grid(row=5, column=0, pady=(5, 35))

