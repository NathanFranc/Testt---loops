
#Calculando a soma e a media dada uma lista

valores = [10, 30, -8, 0, -2, 4]

soma = 0
for valor in valores:
    soma += valor

print(f'A soma dos valores {valores} é: {soma}')

# Media

media = soma / len(valores)
print(f'A media dos valores {valores} é: {media}')

print('\n\n\n')


# Calcule o maior valor da sequencia

valores = [10, 30, 10, 10, 10]

maximo = valores[0]
for valor in valores:
    if valor > maximo :
        maximo = valor
        
print(f'O valor maximo dos valores {valores} é: {maximo}')


# Print todas as palavras com pelo menos 5 caracteristicas

palavras = ['sol', 'python', 'cinema', 'carro']
for palavra in palavras:
    if len(palavra) >= 5:
      print(f'Econtrada palavra com 5+ caracteres: {palavra}')