livros = []

def cadastrar_livro():
    nome = input('Digite o nome do livro: ')
    livros.append(nome)
    print('livro cadastrado com sucesso!')

def listar_livros():
    if len(livros) == 0:
        print('Nenhum livro Cadastrado.')
    else:
        print('LIVROS CADASTRADOS')
        for livro in livros:
            print('->', livro)

def remover_livro():
    nome = input('Digite o nome do livro para remover: ')
    if nome in livros:
        livros.remove(nome)
        print('Livro removido com sucesso!')
    else:
        print('Livro não encontrado.')

while True:
    print('SISTEMA DE BIBLIOTECA')
    print('1 - Cadastrar livro')
    print('2 - Listar livros')
    print('3 - Remover livro')
    print('0 - sair')

    opcao = input('escolha uma opção: ')

    if opcao == '1':
        cadastrar_livro()
    elif opcao == '2':
        listar_livros()
    elif opcao == '3':
        remover_livro()
    elif opcao == '0':
        print('Encerrando o sistema...')
        break
    else:
        print('Opção Inválida.')