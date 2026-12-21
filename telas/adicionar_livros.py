import tkinter as tk
from tkinter import ttk, messagebox
from banco.autores import listar_autores
from banco.livros import (listar_livros, cadastro_livros, atualizar_livros, excluir_livro)

def abrir_tela_adicionar(janela_principal):
    janela = tk.Toplevel(janela_principal)
    janela.title("Adicionar um Livro")
    janela.geometry("1200x600")
    janela.minsize(1200, 600)
    janela.resizable(False, False)

    titulo = tk.Label(janela, text="Cadastramento de Livros", font=("Arial, 15"))
    titulo.pack()

    frame_conteudo = ttk.Frame(janela)
    frame_conteudo.pack(fill="both", expand=True)

    # frame dados
    frame_dados = ttk.Frame(frame_conteudo)
    frame_dados.grid(row=0, column=0, padx=50, pady=20, sticky="n")

    # frame lista
    frame_lista = ttk.Frame(frame_conteudo)
    frame_lista.grid(row=0, column=1, padx=50, pady=20, sticky="n")

    # titulo
    titulo_livro = tk.Label(frame_dados, text="Título:")
    titulo_livro.grid(row=0, column=0, sticky="w")

    campo_titulo = tk.Entry(frame_dados, width=35, font=("Arial", 12))
    campo_titulo.grid(row=1, column=0, pady=(0, 10))

    # genero
    genero_livro = tk.Label(frame_dados, text="Gênero:")
    genero_livro.grid(row=2, column=0, sticky="w")

    campo_genero = tk.Entry(frame_dados, width=35, font=("Arial", 12))
    campo_genero.grid(row=3, column=0, pady=(0, 10))

    # autor
    autor_livro = tk.Label(frame_dados, text="Autor:")
    autor_livro.grid(row=4, column=0, sticky="w")

    autores = listar_autores()
    nomes_autores = [autor["nome"] for autor in autores]
    campo_autor = ttk.Combobox(frame_dados, values=nomes_autores, state="readonly", width=50)
    campo_autor.grid(row=5, column=0, pady=(0, 10))

    # lançamento
    lancamento_livro = tk.Label(frame_dados, text="Lançamento:")
    lancamento_livro.grid(row=6, column=0, sticky="w")

    campo_lancamento = tk.Entry(frame_dados, width=35, font=("Arial", 12))
    campo_lancamento.grid(row=7, column=0, pady=(0, 10))

    # paginas
    paginas_livro = tk.Label(frame_dados, text="Páginas:")
    paginas_livro.grid(row=8, column=0, sticky="w")

    campo_paginas = tk.Entry(frame_dados, width=35, font=("Arial", 12))
    campo_paginas.grid(row=9, column=0, pady=(0, 10))

    # nota
    nota_livro = tk.Label(frame_dados, text="Nota:")
    nota_livro.grid(row=10, column=0, sticky="w")

    campo_nota = tk.Entry(frame_dados, width=35, font=("Arial", 12))
    campo_nota.grid(row=11, column=0, pady=(0, 10))

    #numero de livros
    num_livro = tk.Label(frame_dados, text="Número do Livro:")
    num_livro.grid(row=12, column=0, sticky="w")

    campo_numlivro = tk.Entry(frame_dados, width=35, font=("Arial", 12))
    campo_numlivro.grid(row=13, column=0, pady=(0, 10))

    # lido
    lido_livro = tk.Label(frame_dados, text="Lido:")
    lido_livro.grid(row=14, column=0, sticky="w")

    campo_lido = ttk.Combobox(frame_dados, values=["Sim", "Não"], state="readonly", width=50)
    campo_lido.set("")
    campo_lido.grid(row=15, column=0, pady=(0, 10), sticky="w")

    # tenho
    tenho_livro = tk.Label(frame_dados, text="Tenho:")
    tenho_livro.grid(row=16, column=0, sticky="w")

    campo_tenho = ttk.Combobox(frame_dados, values=["Sim", "Não"], state="readonly", width=50)
    campo_tenho.set("")
    campo_tenho.grid(row=17, column=0, pady=(0, 10), sticky="w")

    titulo_lista = tk.Label(frame_lista, text="Lista de Livros:", font=("Arial", 10))
    titulo_lista.grid(row=0, column=0, sticky="w", pady=(0,10))

    lista_livros = ttk.Treeview(frame_lista, columns=("titulo", "genero", "autor", "lancamento", "paginas", "nota", "lido", "numero_de_livros", "tenho"), displaycolumns=("titulo", "genero", "autor"), show="headings", height=12)

    lista_livros.heading("titulo", text="Título")
    lista_livros.heading("genero", text="Gênero")
    lista_livros.heading("autor", text="Autor")

    lista_livros.column("titulo", width=200)
    lista_livros.column("genero", width=200)
    lista_livros.column("autor", width=200)

    lista_livros.grid(row=1, column=0)


    def adicionar():
        titulo = campo_titulo.get().strip()
        genero = campo_genero.get().strip()
        autor = campo_autor.get().strip()

        autor_id = next((a["id"] for a in autores if a["nome"] == autor), None)

        lancamento = campo_lancamento.get().strip()
        paginas = campo_paginas.get().strip()
        nota = campo_nota.get().strip()
        lido = campo_lido.get().strip()
        numero_de_livros = campo_numlivro.get().strip()
        tenho = campo_tenho.get().strip()

        if not all([titulo, genero, autor, lancamento, paginas, nota, lido, numero_de_livros, tenho]):
            messagebox.showwarning("Tem alguma coisa errado!", "Preencha todos os campos!")
            return

        if autor_id is None:
            messagebox.showwarning("Aviso", "Selecione um autor cadastrado!")
            return
        try:
            paginas = int(paginas)
        except ValueError:
            messagebox.showerror("Aviso!", "Valor de páginas incorreto, Adicione somente valores inteiros (Ex.: 100)")
            return

        lido = True if lido == "Sim" else False
        tenho = True if tenho == "Sim" else False

        cadastro_livros(titulo, genero, lancamento, paginas, numero_de_livros, nota, tenho, lido, autor_id)
        messagebox.showinfo("Sucesso!", "Livro adicionado com sucesso!")

    def apagar_livro():
        selecionar = lista_livros.selection()

        if not selecionar:
            messagebox.showwarning("Aviso", "Selecione um livro para ser apagado!")
        else:
            messagebox.showinfo("Sucesso!", "Livro excluído com sucesso!")
            return

        lista_livros.delete(*selecionar)

    botao_adicionar = ttk.Button(frame_dados, text="Adicionar", width=20, command=adicionar)
    botao_adicionar.grid(row=18, column=0, pady=10)

    botao_apagar = tk.Button(frame_lista, text="Apagar", width=20, command=apagar_livro)
    botao_apagar.grid(row=2, column=0, pady=20)
