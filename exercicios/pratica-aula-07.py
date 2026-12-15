#ex de formatacao
n = input('seu nome: ')
print('olá, {:=^20}'.format(n))
# quando nao precisa de variavel no futuro
n1 = int(input('digite um numero: '))
n2 = int(input('digite outro numero: '))
print('A soma entre {} e {} vale {}'.format(n1, n2, n1+n2))
# print('A soma é: {}'.format(n1+n2))
# usando variaveis
n3 = int (input('digite um numero: '))
n4 = int (input ('digite outro numero: '))
s = n3+n4
m = n3*n4
d = n3/n4
di = n3//n4
pt = n3**n4
print('A soma é {}, a multiplicação é {} e a divisão é {:.2}. Já a divisão inteira é {} e a potência é {}.'.format(s,m,d,di,pt))
# pra quebra linha da mensagem do print, use: \n
# pra colar a linha entre os prints, use: end=' '