# Duas listas print todos os valores que aparecem duplicados nas duas listas

lista_1 = [10, 8, 4, 6, 11, 22, -4, -8]
lista_2 = [8, 9, 14, 11, 18, 10, -1, -3]

duplicados = []

for lista1 in lista_1:
    for lista2 in lista_2:
        if lista1 == lista2:
            duplicados.append(lista1)
print(f'Valores duplicados encontrados: {duplicados}')
print('\n\n\n')

# Duas litas print algum elemento em comum entre elas ou não

lista_01 = [10.0, 'xx', True]
lista_02 = [0, False, 'xx']

duplicados = []

for list1 in lista_01:
    for list2 in lista_02:
        if list1 == list2:
            duplicados.append(list1)
            
if duplicados:
    print(f'As listas possuem elementos em comum: {duplicados}')
else:
    print(f'As listas não possuem elementos em comum')