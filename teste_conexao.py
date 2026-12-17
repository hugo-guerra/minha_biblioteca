from banco.conexao import conectar

conexao = conectar()

print("Banco conectdo com sucesso!")

conexao.close()