# Sting ou cadeia de cacteres
frase = 'Curso em Video Python'

# Slicing ou Fatiamento
print(frase [9])
print(frase [9:14])
print(frase [9:21])
print(frase[9:21:2])
print(frase[:5])
print(frase[15:])
print(frase[9::3])

# Análise
print('total de cacteres: ', len(frase))
print('total de "o": ', frase.count('o'))
print('total de "o" no trecho: ', frase.count('o', 0, 13))
print('Ache "deo": ', frase.find('deo'))
print('Ache "Android": ', frase.find('Android'))
print('Tem "Curso"? ', 'Curso' in frase)

# Transformação
