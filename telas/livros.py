import tkinter as tk
from tkinter import ttk
from telas.adicionar_livros import abrir_tela_adicionar
from telas.autores import abrir_tela_autores
from banco.livros import listar_livros, pesquisar_livros

def abrir_tela_livros(janela_principal):

    janela_principal.title("Biblioteca")
    janela_principal.state("zoomed")

    titulo_principal = tk.Frame(janela_principal, padx=30, pady=20)
    titulo_principal.pack(fill="both", expand=True)

    titulo = tk.Label(titulo_principal, text="Biblioteca", font=("Ariel", 20))
    titulo.pack(pady=(0,35))

    frame_pesquisa = tk.Frame(titulo_principal)
    frame_pesquisa.pack(fill="x", pady=(0, 15))

    campo_pesquisar = ttk.Entry(frame_pesquisa, width=40)
    campo_pesquisar.pack(side="right", padx=(0, 10))

    campo_pesquisar.bind("<KeyRelease>", lambda event: pesquisar())

    label_pesquisa = tk.Label(frame_pesquisa, text="Pesquisar:", font=("Arial", 10))
    label_pesquisa.pack(side="right", padx=(0, 10))

    tabela_livros = tk.Frame(titulo_principal)
    tabela_livros.pack(fill="x")

    colunas = ("titulos", "generos", "autores", "lancamento", "paginas", "nota", "lido", "quantidade_de_livros", "tenho")
    tabela = ttk.Treeview(tabela_livros, columns=colunas, show="headings", height=35)

    tabela.heading("titulos", text="Títulos")
    tabela.heading("generos", text="Gêneros")
    tabela.heading("autores", text="Autores")
    tabela.heading("lancamento", text="Lançamento")
    tabela.heading("paginas", text="Páginas")
    tabela.heading("nota", text="Nota")
    tabela.heading("lido", text="Lido")
    tabela.heading("quantidade_de_livros", text="N° de Livros")
    tabela.heading("tenho", text="Tenho")

    tabela.column("titulos", width=150, anchor="center")
    tabela.column("generos", width=130, anchor="center")
    tabela.column("autores", width=100, anchor="center")
    tabela.column("lancamento", width=90, anchor="center")
    tabela.column("paginas", width=40, anchor="center")
    tabela.column("nota", width=20, anchor="center")
    tabela.column("lido", width=20, anchor="center")
    tabela.column("quantidade_de_livros", width=20, anchor="center")
    tabela.column("tenho", width=20, anchor="center")

    tabela.pack(fill="x")

    contador_tenho = tk.Label(titulo_principal, text="Livros que tenho: 0", font=("Arial", 12))
    contador_tenho.pack(anchor="e")

    contador_nao_tenho = tk.Label(titulo_principal, text="Livro que não tenho: 0", font=("Arial", 12))
    contador_nao_tenho.pack(anchor="e")

    def pesquisar():
        termo = campo_pesquisar.get().strip()

        for item in tabela.get_children():
            tabela.delete(item)

        livros = pesquisar_livros(termo)

        for livro in livros:
            lido = "Sim" if livro["lido"] == 1 else "Não"
            tenho = "Sim" if livro["tenho"] == 1 else "Não"

            tabela.insert("", "end", values=(livro["titulo"], livro["genero"], livro["nome"], livro["lancamento"], livro["paginas"], livro["nota"], lido, livro["n_de_livros"], tenho))

    def atualizar_tabela():
        quantidade_tenho = 0
        quantidade_nao_tenho = 0

        for item in tabela.get_children():
            tabela.delete(item)

        livros = listar_livros()

        for livro in livros:
            lido = "Sim" if livro["lido"] == 1 else "Não"
            tenho = "Sim" if livro["tenho"] == 1 else "Não"

            if livro["tenho"] == 1:
                quantidade_tenho += 1
            else:
                quantidade_nao_tenho += 1

            tabela.insert("", "end", values=(livro["titulo"], livro["genero"], livro["nome"], livro["lancamento"], livro["paginas"], livro["nota"], lido, livro["n_de_livros"], tenho))

        contador_tenho.config(text=f"Livros que tenho: {quantidade_tenho}")
        contador_nao_tenho.config(text=f"Livros que não tenho: {quantidade_nao_tenho}")

    atualizar_tabela()

    botoes = tk.Frame(titulo_principal)

    botoes.pack(fill="x", side="bottom", pady=20)

    botao_adicionar = ttk.Button(botoes, text="Cadastrar Livros", width=25, command=lambda: abrir_tela_adicionar(janela_principal, atualizar_tabela))
    botao_adicionar.pack(side="left")

    botao_autores = ttk.Button(botoes, text="Cadastrar Autores", width=25, command=lambda: abrir_tela_autores(janela_principal))
    botao_autores.pack(side="right")

    janela_principal.mainloop()
