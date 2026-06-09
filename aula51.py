"""
Cuidados com dados mutáveis
= - copiado o valor (imutáveis)
= - aponta para o mesmo valor na memória (mutável)
"""
lista=['michel' , 'maria']
lista_b=lista.copy()
lista[0]='qualquer coisa'
print(lista)
print(lista_b)