
livros = []
for i in range(3):
    print(f'\nCadastro {i+1}')
    livro = {}

    livro['titulo'] = input('Informe o nome do livro: ')
    livro['ano'] = int(input('Informe o ano de publicação: '))
    livro['genero'] = input('Informe o gênero do livro: ')

    # print(livro)
    livros.append(livro)

print(livros)

print('\nLIVROS A PARTIR DE 2020')
for l in livros:
    if l['ano'] >= 2020:
       # print(l)
        print(f'Nome: {l['titulo']}')
        print(f'Ano: {l['ano']}')
              
print('\nPrograma encerrado...')
