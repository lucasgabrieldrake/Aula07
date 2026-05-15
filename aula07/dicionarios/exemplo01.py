produto1 = {} #Dicionário vazio, quando a impressão é a chave
print(produto1)


produto = {
    'nome': 'Notebook',
    'preço': 3500,          #chaves são única, não pode ter repetição
    'marca': 'Lenovo',
    # 'preço': 2000 - não pode repetir a chave
}
print(produto)

print(produto['marca']) # Mostrar um valor especifico

produto['nome'] = 'Notebook HP' #Trocar o valor da chave

produto['tela'] = '17' #Adicionar chave
del produto['marca'] #Apagar chave com o valor inteiro

print(produto.keys()) #Imprimir todas as chaves que existem
print(produto.values()) #Imprimir todos os valores