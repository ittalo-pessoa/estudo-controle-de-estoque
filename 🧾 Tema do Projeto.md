🧾 Tema do Projeto



Sistema de Controle de Estoque para Pequenos Comércios (Budega)





📌 Resumo do Projeto



O projeto consiste no desenvolvimento de um sistema simples de controle de estoque utilizando a linguagem Python integrada ao banco de dados SQLite. A aplicação foi pensada para atender pequenos comércios, como mercearias (budegas), permitindo o gerenciamento básico de produtos de forma prática e eficiente.



O sistema funciona em modo console (terminal), oferecendo ao usuário um menu interativo para realizar operações essenciais como cadastro, consulta, atualização e remoção de produtos. A persistência dos dados é garantida por meio do banco de dados SQLite, permitindo que as informações sejam armazenadas e recuperadas conforme necessário.



O objetivo principal é facilitar o controle de mercadorias, reduzindo erros manuais e melhorando a organização do estoque.





⚙️ Funcionalidades do Sistema

🟢 1. Cadastro de Produtos



Permite inserir novos produtos no sistema, informando:



Nome

Preço

Código (identificador único)

🔵 2. Listagem de Produtos



Exibe todos os produtos cadastrados no banco de dados, permitindo uma visão geral do estoque.



🟡 3. Busca de Produto por Código



Permite localizar um produto específico através do seu código, retornando:



Nome

Preço

Caso não exista, o sistema informa que o produto não foi encontrado.

🟠 4. Atualização de Preço



Possibilita alterar o preço de um produto já cadastrado, utilizando o código como referência.



🔴 5. Exclusão de Produto



Permite remover um produto do sistema com base no seu código.



⚫ 6. Interface Interativa (Menu)



O sistema possui um menu em loop que:



Permite múltiplas operações

Solicita entradas do usuário

Pergunta se deseja continuar após cada ação

🧠 Tecnologias Utilizadas

Python → linguagem principal

SQLite → banco de dados leve e local

SQL (SELECT, INSERT, UPDATE, DELETE) → manipulação dos dados

🎯 Objetivo do Projeto



Criar uma solução simples e funcional para controle de estoque, ao mesmo tempo em que aplica conceitos fundamentais de:



Programação em Python

Banco de dados

CRUD (Create, Read, Update, Delete)

