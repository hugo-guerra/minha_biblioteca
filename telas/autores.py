import tkinter as tk
from tkinter import ttk

def abrir_tela_autores(janela):
    tela = tk.Toplevel(janela)
    tela.title("Cadastro de Autores")
    tela.geometry("1200x600")
    tela.resizable(False, False)