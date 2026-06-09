"""
faça uma lista de compras com listas
o usuario deve ter a posibilidade de 
inserir , apagar e listar valores da sua lista
nao permita que o programa quebre com erros de indices 
inexistentes na lista
"""
import os
lista=[]
while True:
    print('selecione uma opçao')
    opcao=input('[i]nserir [a]pagar [l]istar: ' )
    if opcao =='i':
        os.system('cls')
        valor=input('valor: ')
        lista.append(valor)
    elif opcao =='a':
        indice_str=input('escolha o indice para apagar: ')
        try:
            indice=int(indice_str)
            del lista[indice]
        except ValueError:
            print('por favor  digite um numero inteiro') 
        except IndexError:
            print('indice nao exite na lista')
        except Exception:
            print('erro desconhceido')           
    elif opcao == 'l':
        os.system('cls')
        if len(lista) ==0:
            print('nada para listar')
        for i ,valor in enumerate(lista):
            print(i,valor)    


