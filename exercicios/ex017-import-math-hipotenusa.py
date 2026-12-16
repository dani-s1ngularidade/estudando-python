import math
n1 = float(input('Digite o valor do cateto 1: '))
n2 = float(input('Digite o valor do cateto 2: '))
h = math.hypot(n1, n2)
print('A hipotenusa é: {:.2f}'.format(h))
