def dobro(n):
    d = n * 2
    return d


num = int(input('Informe o número: '))
resultado_dobro = dobro(num)
print(f'\nO dobro é: {resultado_dobro}')


def triplo(t):
    c = t * 3
    return c

resultado_triplo = triplo(num)
print(f'O triplo é: {resultado_triplo}')

def quadrado(q):
    b = q * q
    return b

resultado_quadrado = quadrado(num)
print(f'O quadrado é: {resultado_quadrado}')
    