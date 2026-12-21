from banco.conexao import conectar

def cadastro_livros(titulo, genero, lancamento, paginas, numero_de_livro, nota, tenho, lido, autor_id):
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO livros
        (titulo, genero, lancamento, paginas, n_de_livros, nota, tenho, lido, autor_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (titulo, genero, lancamento, paginas, numero_de_livro, nota, tenho, lido, autor_id))

    conexao.commit()
    conexao.close()