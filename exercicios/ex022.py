# Manipulando texto
from os.path import join

nome = (input('Digite seu nome completo: '))
print('Maiúscula:', nome.upper())
print('Minúcula:', nome.lower())

grupos = nome.split()
print('Quantidade de caracteres do primeiro nome:', len(grupos[0]))

espaco = nome.count(' ')
total = len(nome) - espaco

print('Quantidade total de caracteres sem espaço:', total)

print('-'*40)
print('-'*40)

# Aprimorando o código

nome = str(input('Digite seu nome completo: ')).strip()
print('Analisando...')
print('Seu nome em maiúsculo é {}'.format(nome.upper()))
print('Seu nome em minúsculo é {}'.format(nome.lower()))
print('Seu nome tem ao todo: {} caracteres'.format(len(nome) - nome.count(' ')))
print('Seu primeiro nome é {} e tem {} caracteres'.format(grupos[0], len(grupos[0])))

print('*Seu primeiro nome tem {} caracteres'.format(nome.find(' ')))
# o metodo find foi um truque de lógica. Se digitar apenas o primeiro nome vai retornar -1
