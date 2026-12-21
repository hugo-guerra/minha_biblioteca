from banco.conexao import conectar

def listar_autores():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM autores")

    autores = cursor.fetchall()

    conexao.close()

    return autores

def cadastro_autores(nome, nacionalidade, data_nascimento):
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO autores
        (nome, nacionalidade, data_nasc)
        VALUES (?, ?, ?)
    """, (nome, nacionalidade, data_nascimento))

    conexao.commit()
    conexao.close()

def atualizar_autores(id_autor, nome, nacionalidade, data_nascimento):
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE autores
        SET nome = ?,
            nacionalidade = ?,
            data_nasc = ?
        WHERE id = ?
    """, (nome, nacionalidade,data_nascimento, id_autor))

    conexao.commit()
    conexao.close()

def excluir_autor(id_autor):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM autores
        WHERE id = ?
    """, (id_autor,))

    conexao.commit()
    print(cursor.rowcount)
    conexao.close()
    