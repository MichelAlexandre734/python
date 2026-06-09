"""
Iterando strings com while
"""
nome='michel alexandre'
indice=0
novo_nome=''
while indice < len(nome):
    print(nome[indice])
    letra=nome[indice]
    novo_nome+=letra
    indice+=1
print(novo_nome)    