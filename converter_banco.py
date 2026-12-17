import sqlite3
from pathlib import Path

pasta = Path(__file__).parent / "banco"

pasta.mkdir(exist_ok=True)

caminho = pasta / "biblioteca.db"

conexao = sqlite3.connect(caminho)

conexao.execute("PRAGMA foreign_keys = ON")

conexao.execute("""
CREATE TABLE IF NOT EXISTS autores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(50),
    nacionalidade VARCHAR(50),
    data_nasc DATE      
)
""")

conexao.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(100) NOT NULL,
    genero VARCHAR(50),
    lancamento VARCHAR(50),
    paginas INT,
    n_de_livros VARCHAR(15),
    nota VARCHAR(5),
    tenho BOOLEAN,
    lido BOOLEAN,
    autor_id INT,
    FOREIGN KEY (autor_id) REFERENCES autores(id)
)
""")

conexao.commit()

conexao.close()

print("Banco de dados criado com sucesso!")