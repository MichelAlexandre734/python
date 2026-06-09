"""
enumerate - enumera iteráveis (índices)
"""
lista=['maria', 'helena','michel']
lista.append('joao')

# lista_enumerda=list(enumerate(lista))
# print(lista_enumerda)

for  item in enumerate(lista):
    print('for da tupla')
    for valor in item:
         print(f'\t{valor}')

   
   

