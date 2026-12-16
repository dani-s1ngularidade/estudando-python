# Sting ou cadeia de cacteres
frase = 'Curso em Vídeo Python'
frase2 = '   Aprenda Python  '

# Slicing ou Fatiamento
print('== Fatiamento ==')

print(frase [9])
print(frase [9:14])
print(frase [9:21])
print(frase[9:21:2]) #pula de 2 em 2
print(frase[:5])
print(frase[15:])
print(frase[::2]) # do inicio ao fim, pula de 2 em 2
print(frase[9::3]) #aninhamento: trecho a é 9: / trecho b é :3 do trecho a

print('-'*30)

# Análise
print('== Análise ==')

print('total de cacteres:', len(frase))
print('total de "o":', frase.count('o'))
print('total de "o" no trecho:', frase.count('o', 0, 13))
print('Ache "deo":', frase.find('deo'))
print('Ache "Android":', frase.find('Android'))
print('Tem "Curso"?', 'Curso' in frase)

print('-'*30)

# Transformação - Métodos
print('== Transformação & Métodos== ')

print('replace:', frase.replace('Python', 'Android'))
print('método upper:', frase.upper())
print('lower:', frase.lower())
print('capitalize:', frase.capitalize())
print('title:', frase.title())
print('strip:', frase2.strip())
print('rstrip - direita:', frase2.rstrip())
print('lstrip - esquerda:', frase2.lstrip())

print('-'*30)

# Divisão
print('== Divisão ==')

lista = frase.split()
print('Join:', lista)
print('Ache o caracter 3 do item 2:', lista[2][3])

print('-'*30)

# Junção
print('== Junção ==')

print('Join:', '-'.join(lista))

print('-'*30)

# Mixando
print('== Fazendo um Mix ==')

print('upper + count:', frase.upper().count('O'))

print('-'*30)
# Texto longo usa """

print('== Texto longo ==')

print("""Lorem Ipsum is simply dummy text of 
the printing and typesetting industry. 
Lorem Ipsum has been the industry's standard 
dummy text ever since 1966.""")
