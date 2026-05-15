def saudacao2(nome): 
    print(f'\nOlá {nome}, como vai?')
    print(f'Você está bem, {nome}?')

def saudacao(): 
    print('Olá, como vai?')
    print('Você está bem?')

def soma(a, b):
    print(f'Valor de a é {a}')
    print(f'Valor de b é {b}')
    r = a + b
    return r

#nome = input('Informe o seu nome: ')
#saudacao2(nome) # O parenteses é necessário para identificar que ela é uma função
#saudacao2('Maria')
#saudacao2('Pedro')
# -------------------------------------------------------------------------------------

#total = soma(5, 9)
#print(total)
# -------------------------------------------------------------------------------------

for i in range(3):
    num1 = int(input('\nDigite um número: '))
    num2 = int(input('Digite um número: '))
    resposta = soma(num1, num2)
    print(f'\nResultado {resposta}')