"""
split e join com list e str
split - divide uma string (list)
join - une uma string
"""
frase='  olha so que    , coisa interesante     '
lisa_de_palavras_cruas=frase.split(', ')
lista_frases=[]
for i,frase in enumerate(lisa_de_palavras_cruas):
    lista_frases.append(lisa_de_palavras_cruas[i].strip())
# print(lista_frases)
frases_unidas='-'.join(lista_frases)
print(frases_unidas)
