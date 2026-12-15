import tkinter as tk
from tkinter import ttk, messagebox

def abrir_tela_adicionar(janela_principal):
    janela = tk.Toplevel(janela_principal)
    janela.title("Adicionar um Livro")
    janela.geometry("1200x600")
    janela.minsize(1200, 600)
    janela.resizable(False, False)

    titulo = tk.Label(janela, text="Cadastramento de Livros", font=("Arial, 15"))
    titulo.pack()

    tk.Label(janela, text="Título:").pack(anchor="w")

    campo_titulo = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_titulo.pack(pady=(0, 10))

    tk.Label(janela, text="Gênero:").pack(anchor="w")

    campo_genero = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_genero.pack(pady=(0, 10))

    tk.Label(janela, text="Autor:").pack(anchor="w")

    campo_autor = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_autor.pack(pady=(0, 10))

    tk.Label(janela, text="Lançamento:").pack(anchor="w")

    campo_lancamento = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_lancamento.pack(pady=(0, 10))

    tk.Label(janela, text="Páginas:").pack(anchor="w")

    campo_paginas = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_paginas.pack(pady=(0, 10))

    tk.Label(janela, text="Nota:").pack(anchor="w")

    campo_nota = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_nota.pack(pady=(0, 10))

    tk.Label(janela, text="Número do Livro:").pack(anchor="w")

    campo_numlivro = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_numlivro.pack(pady=(0, 10))

    tk.Label(janela, text="Lido:").pack(anchor="w")

    campo_lido = ttk.Combobox(janela, values=["Sim", "Não"], state="readonly", width=50)
    campo_lido.set("")
    campo_lido.pack(pady=(0, 10))

    tk.Label(janela, text="Tenho:").pack(anchor="w")

    campo_tenho = ttk.Combobox(janela, values=["Sim", "Não"], state="readonly", width=50)
    campo_tenho.set("")
    campo_tenho.pack(pady=(0, 10))


    lista_livros = ttk.Treeview(janela, columns=("titulo", "genero", "autor", "lancamento", "paginas", "nota", "lido", "numero_de_livros", "tenho"), displaycolumns=("titulo", "genero", "autor"), show="headings", height=12)

    lista_livros.heading("titulo", text="Título")
    lista_livros.heading("genero", text="Gênero")
    lista_livros.heading("autor", text="Autor")

    lista_livros.column("titulo", width=80)
    lista_livros.column("genero", width=30)
    lista_livros.column("autor", width=40)

    lista_livros.pack()


    def adicionar():
        titulo = campo_titulo.get().strip()
        genero = campo_genero.get().strip()
        autor = campo_autor.get().strip()
        lancamento = campo_lancamento.get().strip()
        paginas = campo_paginas.get().strip()
        nota = campo_nota.get().strip()
        lido = campo_lido.get().strip()
        numero_de_livros = campo_numlivro.get().strip()
        tenho = campo_tenho.get().strip()

        if not all([titulo, genero, autor, lancamento, paginas, nota, lido, numero_de_livros, tenho]):
            messagebox.showwarning("Tem alguma coisa errado!", "Preencha todos os campos!")
        else:
            messagebox.showinfo("Sucesso!", "Livro adicionado com sucesso!")

    def apagar_livro():
        selecionar = lista_livros.selection()

        if not selecionar:
            messagebox.showwarning("Aviso", "Selecione um livro para ser apagado!")

        lista_livros.delete(*selecionar)

    botao_adicionar = ttk.Button(janela,text="Adicionar", width=20, command=adicionar)
    botao_adicionar.pack(pady=10)

    botao_apagar = tk.Button(janela, text="Apagar", width=20, command=apagar_livro)
    botao_apagar.pack(pady=15)
