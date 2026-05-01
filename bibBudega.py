import sqlite3
bd = sqlite3.connect("C:/Users/Ittalo Pessoa/Desktop/Controle de Estoque/Budega")
cursor = bd.cursor()

def cadastrarProduto(nome,preco,codigo):
    cursor.execute("""INSERT INTO Produtos(nome,preco,codigo)
                            VALUES(?,?,?)""",(nome,preco,codigo))
    bd.commit()
    print("Produto cadastrado com sucesso!")

def buscarTodosOsProdutos():
    cursor.execute("SELECT * FROM Produtos;")
    produtos = cursor.fetchall()
    return produtos

def buscarProdutoPorCodigo(codigo):
    cursor.execute("""SELECT nome,preco FROM Produtos
                        WHERE codigo = ?""", (codigo,))
    produto = cursor.fetchone()
    if(produto == None):
        return "Produto não encontrado!"
    return produto

def atualizarPrecoDoProduto(codigo,novoPreco):
    cursor.execute("""UPDATE Produtos SET preco = ?
                            WHERE codigo = ?""", (novoPreco,codigo))
    bd.commit()
    print("Produto atualizado com sucesso!")

def deletarProduto(codigo):
    cursor.execute("""DELETE FROM Produtos
                            WHERE codigo = ?""", (codigo,))
    bd.commit()
    print("Produto deletado com sucesso!")














    
   


    
