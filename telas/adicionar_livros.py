import tkinter as tk
from tkinter import ttk, messagebox
from banco.autores import listar_autores
from banco.livros import (listar_livros, cadastro_livros, atualizar_livros, excluir_livro)
TITULO_SUCESSO = "Sucesso!"

def criar_campos(frame_dados, autores):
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

    return (campo_titulo, campo_genero, campo_autor, campo_lancamento, campo_paginas, campo_nota, campo_numlivro, campo_lido, campo_tenho)

def criar_lista(frame_lista):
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

    return lista_livros

def atualizar_lista(lista_livros):
    for item in lista_livros.get_children():
        lista_livros.delete(item)

    livros = listar_livros()

    for livro in livros:
        lista_livros.insert("", "end", iid=str(livro["id"]), values=(livro["titulo"], livro["genero"], livro["nome"]))

def obter_dados_livros(janela, campos, autores):

    (campo_titulo, campo_genero, campo_autor, campo_lancamento, campo_paginas, campo_nota, campo_numlivro, campo_lido, campo_tenho) = campos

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
        messagebox.showwarning("Tem alguma coisa errado!", "Preencha todos os campos!", parent=janela)
        return

    autor_id = next((a["id"] for a in autores if a["nome"] == autor), None)

    if autor_id is None:
        messagebox.showwarning("Aviso", "Selecione um autor cadastrado!", parent=janela)
        return
    try:
        paginas = int(paginas)
    except ValueError:
        messagebox.showerror("Aviso!", "Valor de páginas incorreto, Adicione somente valores inteiros (Ex.: 100)", parent=janela)
        return None

    lido = True if lido == "Sim" else False
    tenho = True if tenho == "Sim" else False

    return (titulo, genero, lancamento, paginas, numero_de_livros, nota, tenho, lido, autor_id)

def adicionar(janela, campos, autores, lista_livros, atualizar_principal, limpar_campos):
    dados = obter_dados_livros(janela, campos, autores)

    if dados is None:
        return

    cadastro_livros(*dados)

    atualizar_lista(lista_livros)
    atualizar_principal()

    limpar_campos()

    messagebox.showinfo(TITULO_SUCESSO, "Livro adicionado com sucesso!", parent=janela)
    limpar_campos()

def apagar_livro(janela, lista_livros, atualizar_principal, limpar_campo):
    selecionar = lista_livros.selection()

    if not selecionar:
        messagebox.showwarning("Aviso", "Selecione um livro para ser apagado!", parent=janela)
        return

    livro_id = int(selecionar[0])

    confirmar = messagebox.askyesno("Confirmar exclusão", "Tem certeza de que deseja excluir este livro?", parent=janela)

    if not confirmar:
        return

    excluir_livro(livro_id)
    atualizar_lista(lista_livros)
    atualizar_principal()
    limpar_campo()

    messagebox.showinfo(TITULO_SUCESSO, "Livro excluído com sucesso!", parent=janela)

def abrir_tela_adicionar(janela_principal, atualizar_principal):
    janela = tk.Toplevel(janela_principal)

    janela.transient(janela_principal)
    janela.grab_set()
    janela.focus_set()

    id_livro_selecionado = None
    janela.title("Adicionar um Livro")
    janela.geometry("1200x600")
    janela.minsize(1200, 600)
    janela.resizable(False, False)

    titulo = tk.Label(janela, text="Cadastramento de Livros", font=("Arial", 15))
    titulo.pack()

    frame_conteudo = ttk.Frame(janela)
    frame_conteudo.pack(fill="both", expand=True)

    # frame dados
    frame_dados = ttk.Frame(frame_conteudo)
    frame_dados.grid(row=0, column=0, padx=50, pady=20, sticky="n")

    # frame lista
    frame_lista = ttk.Frame(frame_conteudo)
    frame_lista.grid(row=0, column=1, padx=30, pady=30, sticky="n")

    autores = listar_autores()

    campos = criar_campos(frame_dados, autores)

    (campo_titulo, campo_genero, campo_autor, campo_lancamento, campo_paginas, campo_nota, campo_numlivro, campo_lido, campo_tenho) = campos

    lista_livros = criar_lista(frame_lista)

    atualizar_lista(lista_livros)

    def limpar_campo():
        nonlocal id_livro_selecionado

        id_livro_selecionado = None

        campo_titulo.delete(0, tk.END)
        campo_genero.delete(0, tk.END)
        campo_autor.set("")
        campo_lancamento.delete(0, tk.END)
        campo_paginas.delete(0, tk.END)
        campo_nota.delete(0, tk.END)
        campo_numlivro.delete(0, tk.END)
        campo_lido.set("")
        campo_tenho.set("")

        selecionar = lista_livros.selection()

        if selecionar:
            lista_livros.selection_remove(*selecionar)

    def carregar_livros(event):
        nonlocal id_livro_selecionado
        selecionar = lista_livros.selection()

        if not selecionar:
            return

        id_livro_selecionado = int(selecionar[0])

        livros = listar_livros()

        livro = next((l for l in livros if l ["id"] == id_livro_selecionado), None)

        if livro is None:
            return

        campo_titulo.delete(0, tk.END)
        campo_titulo.insert(0, livro["titulo"])

        campo_genero.delete(0, tk.END)
        campo_genero.insert(0, livro["genero"])

        campo_autor.set(livro["nome"])

        campo_lancamento.delete(0, tk.END)
        campo_lancamento.insert(0, livro["lancamento"])

        campo_paginas.delete(0, tk.END)
        campo_paginas.insert(0, livro["paginas"])

        campo_nota.delete(0, tk.END)
        campo_nota.insert(0, livro["nota"])

        campo_numlivro.delete(0, tk.END)
        campo_numlivro.insert(0, livro["n_de_livros"])

        campo_lido.set("Sim" if livro["lido"] else "Não")

        campo_tenho.set("Sim" if livro["tenho"] else "Não")

    lista_livros.bind("<Double-1>", carregar_livros)

    def atualizar():
        nonlocal id_livro_selecionado

        if id_livro_selecionado is None:
            messagebox.showwarning("Aviso", "Selecione uma livro para atualizar!", parent=janela)
            return

        dados = obter_dados_livros(janela, campos, autores)

        if dados is None:
            return

        atualizar_livros(id_livro_selecionado, *dados)
            
        atualizar_lista(lista_livros)
        atualizar_principal()

        limpar_campo()

        messagebox.showinfo(TITULO_SUCESSO, "Livro atualizado com sucesso!", parent=janela)
    
    botao_adicionar = ttk.Button(frame_dados, text="Adicionar", width=20, command=lambda: adicionar(janela, campos, autores, lista_livros, atualizar_principal, limpar_campo))
    botao_adicionar.grid(row=18, column=0, pady=0)

    botao_atualizar = ttk.Button(frame_dados, text="Atualizar", width=20, command=atualizar)
    botao_atualizar.grid(row=20, column=0, pady=0)

    botao_apagar = tk.Button(frame_lista, text="Apagar", width=20, command=lambda: apagar_livro(janela, lista_livros, atualizar_principal, limpar_campo))
    botao_apagar.grid(row=2, column=0, pady=20)
