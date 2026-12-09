import tkinter as tk
from tkinter import ttk
import sqlite3

janela_principal = tk.Tk()

janela_principal.title("Biblioteca")
janela_principal.geometry("1200x650")
janela_principal.minsize(900, 500)

titulo_principal = tk.Frame(janela_principal, padx=30, pady=20)
titulo_principal.pack(fill="both", expand=True)

titulo = tk.Label(titulo_principal, text="Biblioteca", font=("Ariel, 20"))
titulo.pack(pady=(0,35))

colunas = ("titulos", "generos", "autores", "lancamento", "paginas", "nota", "lido", "quantidade_de_livros", "tenho")
tabela = ttk.Treeview(janela_principal, columns=colunas, show="headings")

tabela.heading("titulos", text="Títulos")
tabela.heading("generos", text="Gêneros")
tabela.heading("autores", text="Autores")
tabela.heading("lancamento", text="Lançamento")
tabela.heading("paginas", text="Páginas")
tabela.heading("nota", text="Nota")
tabela.heading("lido", text="Lido")
tabela.heading("quantidade_de_livros", text="N° de Livros")
tabela.heading("tenho", text="Tenho")

tabela.column("titulos", width=150)
tabela.column("generos", width=130)
tabela.column("autores", width=100)
tabela.column("lancamento", width=90)
tabela.column("paginas", width=40)
tabela.column("nota", width=20)
tabela.column("lido", width=20)
tabela.column("quantidade_de_livros", width=20)
tabela.column("tenho", width=20)

tabela.pack(fill="both", expand=True)



janela_principal.mainloop()
