# Manipulando texto
from os.path import join

nome = input('Digite seu nome completo: ')

print('Maiúscula:', nome.upper())
print('Minúcula:', nome.lower())

grupos = nome.split()
print('Quantidade de caracteres do primeiro nome:', len(grupos[0]))

espaco = nome.count(' ')
total = len(nome) - espaco

print('Quantidade total de caracteres sem espaço:', total)
