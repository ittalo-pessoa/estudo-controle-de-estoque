import bibBudega
continua = "sim"
print("BEM - VINDO A BUDEGA DO 2º INFO A")
while(continua == "sim"):
    print("ESCOLHA UMA DAS OPÇÕES.")
    print("1 - CADASTRAR PRODUTO:")
    print("2 - BUSCAR TODOS OS PRODUTOS:")
    print("3 - BUSCAR PRODUTO POR CÓDIGO:")
    print("4 - ATUALIZAR PREÇO DO PRODUTO:")
    print("5 - APAGAR PRODUTO:")
    escolha = int(input("Digite sua escolha: "))
    if(escolha == 1):
        nome = input("NOME DO PRODUTO: ")
        preco = float(input("PREÇO DO PRODUTO: "))
        codigo = int(input("CÓDIGO DO PRODUTO: "))
        bibBudega.cadastrarProduto(nome,preco,codigo)
    elif(escolha == 2):
        produtos = bibBudega.buscarTodosOsProdutos()
        print(produtos)
    elif(escolha == 3):
        codigo = int(input("Digite o código do produto : "))
        produto = bibBudega.buscarProdutoPorCodigo(codigo)
        print(produto)
    elif(escolha == 4):
        codigo = int(input("Digite o código do produto : "))
        preco = float(input("Digite o novo preço do produto: "))
        bibBudega.atualizarPrecoDoProduto(codigo,preco)
    elif(escolha == 5):
        codigo = int(input("Digite o código do produto que você quer apagar : "))
        bibBudega.deletarProduto(codigo)        
    continua = input("Deseja continuar ? ")
print("OBRIGADO POR USAR ESSA BUDEGA :)")   
