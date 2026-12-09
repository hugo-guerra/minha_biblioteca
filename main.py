import tkinter as tk
from telas.livros import abrir_tela_livros

def main():
    janela = tk.Tk()
    abrir_tela_livros(janela)
    janela.mainloop()

if __name__ == "__main__":
    main()