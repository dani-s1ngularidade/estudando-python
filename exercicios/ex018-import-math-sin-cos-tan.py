import math
angulo = float(input('Digite o ângulo em graus: '))
radiano = math.radians(angulo)

seno = math.sin(radiano)
cosseno = math.cos(radiano)
tangente = math.tan(radiano)

print('O seno é {:.2f}, o cosseno é {:.2f} e a tangente é {:.2f}'.format(seno, cosseno, tangente))
