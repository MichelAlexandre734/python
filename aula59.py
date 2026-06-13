"""
split e join com list e str
split - divide uma string (list)
join - une uma string
"""
frase='  olha so que    , coisa interesante     '
lista_de_palavras=frase.split(',')
lista_frases_fixed=[]
for i,frase in enumerate(lista_de_palavras):
   lista_frases_fixed.append(lista_de_palavras[i].strip())
# print(lista_de_palavras)   
# print(lista_frases_fixed)
frases_unidas=', '.join(lista_de_palavras)
print(frases_unidas)