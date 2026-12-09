import tkinter as tk
from telas.livros import abrir_tela_livros

def main():
    janela_principal = tk.Tk()
    abrir_tela_livros(janela_principal)
    janela_principal.mainloop()

if __name__ == "__main__":
    main()