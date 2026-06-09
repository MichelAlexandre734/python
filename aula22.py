# operadores in e not in
#strings sao iteraveis
#012345
#m i c h e l
#-6-5-4-3-2-1
# nome='michel'
# print(nome[2])
# print(nome[-4])
# print('zero' in nome)
# print('zero'  not in nome)
nome=input('digite seu nome: ')
encontrar=input('digite oque deseja encontrar')
if encontrar in nome:
    print(f'{encontrar} esta em nome')
elif encontrar not in nome:
    print(f'{encontrar} nao esta em nome')
