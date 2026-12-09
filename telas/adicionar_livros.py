import tkinter as tk
from tkinter import ttk, messagebox

def abrir_tela_adicionar(janela_principal):
    janela = tk.Toplevel(janela_principal)
    janela.title("Adicionar um Livro")
    janela.geometry("1200x600")
    janela.minsize(1200, 600)

    titulo = tk.Label(janela, text="Cadastramento de Livros", font=("Arial, 15"))
    titulo.pack()

    tk.Label(janela, text="Título:").pack()

    campo_titulo = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_titulo.pack(pady=(0, 10))

    tk.Label(janela, text="Gênero:").pack()

    campo_genero = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_genero.pack(pady=(0, 10))

    tk.Label(janela, text="Autor:").pack()

    campo_autor = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_autor.pack(pady=(0, 10))

    tk.Label(janela, text="Lançamento:").pack()

    campo_lancamento = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_lancamento.pack(pady=(0, 10))

    tk.Label(janela, text="Páginas:").pack()

    campo_paginas = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_paginas.pack(pady=(0, 10))

    tk.Label(janela, text="Nota:").pack()

    campo_nota = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_nota.pack(pady=(0, 10))

    tk.Label(janela, text="Número do Livro:").pack()

    campo_numlivro = tk.Entry(janela, width=35, font=("Arial", 12))
    campo_numlivro.pack(pady=(0, 10))

    tk.Label(janela, text="Lido:").pack()

    campo_lido = ttk.Combobox(janela, values=["Sim", "Não"], state="readonly", width=50)
    campo_lido.set("")
    campo_lido.pack(pady=(0, 10))

    tk.Label(janela, text="Tenho:").pack()

    campo_tenho = ttk.Combobox(janela, values=["Sim", "Não"], state="readonly", width=50)
    campo_tenho.set("")
    campo_tenho.pack(pady=(0, 10))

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

            if campo_tenho.get() == "" or campo_lido.get() == "":
                messagebox.showwarning("Atenção!", "Selecione Sim ou Não!")

        # ATENÇÃO VERIFICAR O NOME TANTO DO CAMPO_LIDO QUANTO DO CAMPO_TENHO NO BANCO DE DADOS

        
        
            
    
    ttk.Button(janela,text="Adicionar", command=adicionar).pack()



