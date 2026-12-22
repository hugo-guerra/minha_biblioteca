from banco.conexao import conectar

def listar_livros():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT livros.*, autores.nome
        FROM livros
        JOIN autores ON livros.autor_id = autores.id
    """)

    livros = cursor.fetchall()

    conexao.close()

    return livros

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

def atualizar_livros(id_livros, titulo, genero, lancamento, paginas, numero_de_livro, nota, tenho, lido, autor_id):
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE livros
        SET titulo = ?,
            genero = ?,
            lancamento = ?,
            paginas = ?,
            n_de_livros = ?,
            nota = ?,
            tenho = ?,
            lido = ?,
            autor_id = ?
        WHERE id = ?
    """, (titulo, genero, lancamento, paginas, numero_de_livro, nota, tenho, lido, autor_id, id_livros))

    conexao.commit()
    conexao.close()

def excluir_livro(id_livro):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM livros
        WHERE id = ?
    """, (id_livro,))

    conexao.commit()
    conexao.close()

def pesquisar_livros(termo):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT livros.*, autores.nome
        FROM livros
        JOIN autores ON livros.autor_id = autores.id
        WHERE livros.titulo LIKE ?
        OR autores.nome LIKE ?
        OR livros.genero LIKE ?
    """, (f"%{termo}%", f"%{termo}%", f"%{termo}%"))

    livros = cursor.fetchall()
    conexao.close()
    return livros