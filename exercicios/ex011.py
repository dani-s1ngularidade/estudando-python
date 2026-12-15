print('== Calcule a quantidade de tinta para pintar a parede ==')

l = float(input('Digite a largura em metros: '))
h = float(input('Digite a altura em metros: '))

a = l * h

print('A área de pintura é {:.2f} m2. Você vai precisar de {:.2f} litros de tinta.'.format(a, a / 2))

