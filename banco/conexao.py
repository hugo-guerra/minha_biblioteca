import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BANCO_CAMINHO = BASE_DIR / "banco" / "biblioteca.db"

def conectar():
    conexao = sqlite3.connect(BANCO_CAMINHO)

    conexao.execute("PRAGMA foreign_keys = ON")

    conexao.row_factory = sqlite3.Row

    return conexao
