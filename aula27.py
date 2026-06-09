"""
Introdução ao try/except
try -> tentar executar o código
except -> ocorreu algum erro ao tentar executar
"""

numero=input('vou dobrar o numero que voce digitar')
try:
    numero_float=float(numero)

    print(f'o dobro de {numero} é {numero_float*2}')
   
except:
    print('isso nao é  um numero')    
    
# if numero.isdigit():
#     numero_float=float(numero)

#     print(f'o dobro de {numero} é {numero_float*2}')
# else:
#     print('isso nao é  um numero')    