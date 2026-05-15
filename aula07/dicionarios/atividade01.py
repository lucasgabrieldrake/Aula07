clientes = []
for i in range(5):
    print(f'\nRegistro {i+1}')
    dados = {}

    dados['Nome'] = input('Informe o nome completo: ')
    dados['Telefone'] = input('Informe o seu telefone: ')
    dados['e-mail'] = input('Informe seu e-mail: ')

    clientes.append(dados)

# print(clientes)
print('\nLista de Contatos')
for i in clientes:
    print(i)