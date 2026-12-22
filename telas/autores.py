import tkinter as tk
from tkinter import ttk, messagebox
from banco.autores import (listar_autores, cadastro_autores, atualizar_autores, excluir_autor)

def abrir_tela_autores(janela):
    tela = tk.Toplevel(janela)

    tela.transient(janela)
    tela.grab_set()
    tela.focus_set()

    tela.title("Cadastro de Autores")
    tela.geometry("1200x600")
    tela.minsize(1200, 600)
    tela.resizable(False, False)

    titulo = tk.Label(tela, text="Cadastramento de Autores", font=("Arial", 15))
    titulo.pack()
    
    frame_dados = tk.Frame(tela, padx=30, pady=20)
    frame_dados.pack(side="left", expand=True)


    nome_autor = tk.Label(frame_dados,text="Nome:")
    nome_autor.grid(row=0, column=0, sticky="w")

    nome = tk.Entry(frame_dados, width=50, font=("Arial", 12))
    nome.grid(row=1, column=0, pady=(5, 35))

    nacionalidade_autor = tk.Label(frame_dados, text="Nacionalidade:")
    nacionalidade_autor.grid(row=2, column=0, sticky="w")

    nacionalidade = tk.Entry(frame_dados, width=50, font=("Arial", 12))
    nacionalidade.grid(row=3, column=0, pady=(5, 35))

    nascimento_autor = tk.Label(frame_dados, text="Nascimento:")
    nascimento_autor.grid(row=4, column=0, sticky="w")

    nascimento = tk.Entry(frame_dados, width=50, font=("Arial", 12))
    nascimento.grid(row=5, column=0, pady=(5, 35))


    frame_lista = tk.Frame(tela)
    frame_lista.pack(side="right", padx=45, pady=40)

    titulo_lista = tk.Label(frame_lista, text="Lista de Autores:")
    titulo_lista.pack(anchor="w")


    lista_autores = ttk.Treeview(frame_lista, columns=("nome", "nascionalidade", "nascimento"), show="headings", height=8)

    lista_autores.heading("nome", text="Nome")
    lista_autores.heading("nascionalidade", text="Nascionalidade")
    lista_autores.heading("nascimento", text="Nascimento")

    lista_autores.column("nome", width=200)
    lista_autores.column("nascionalidade", width=200)
    lista_autores.column("nascimento", width=200)

    lista_autores.pack()

    def carregar_autores():
        lista_autores.delete(*lista_autores.get_children())
        autores = listar_autores()

        for autor in autores:
            lista_autores.insert("", "end", iid=autor[0], values=(autor[1], autor[2], autor[3]))

    def adicionar():
        nome1 = nome.get().strip()
        nascionalidade1 = nacionalidade.get().strip()
        nascimento1 = nascimento.get().strip()

        if not all([nome1, nascionalidade1, nascimento1]):
            messagebox.showerror("Tem alguma coisa errada!", "Preencha todos os campos!", parent=tela)
            return

        cadastro_autores(nome1, nascionalidade1, nascimento1)
        carregar_autores()

        nome.delete(0, tk.END)
        nacionalidade.delete(0, tk.END)
        nascimento.delete(0, tk.END)

        messagebox.showinfo("Sucesso!", "Autor cadastrado com sucesso!", parent=tela)

        nome.delete(0, tk.END)
        nacionalidade.delete(0, tk.END)
        nascimento.delete(0, tk.END)

    def apagar_autor():
        selecionado = lista_autores.selection()

        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um autor para apagar!", parent=tela)
            return

        id_autor = selecionado[0]

        confirmar = messagebox.askyesno("Confirmar exclusão", "Tem certeza de que deseja excluir este autor(a)?", parent=tela)

        if confirmar:
            excluir_autor(id_autor)
            carregar_autores()

            messagebox.showinfo("Sucesso!", "Autor excluído com sucesso!", parent=tela)

    botao_adicionar = tk.Button(frame_dados, text="Adicionar", width=20, command=adicionar)
    botao_adicionar.grid(row=6, column=0, pady=20)

    botao_apagar = tk.Button(frame_lista, text="Apagar", width=20, command=apagar_autor)
    botao_apagar.pack(pady=33)

    carregar_autores()
