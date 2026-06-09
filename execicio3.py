# primeiro_valor=input('digite um valor: ')
# segundo_valor=input('digite outro valor')

# if primeiro_valor > segundo_valor:
#     print(f'{primeiro_valor=} é maior doque o {segundo_valor=}')
# elif segundo_valor>primeiro_valor:
#     print(f'{segundo_valor=} é maior doque {primeiro_valor=}') 
import os   
economicos=[]
normais=[]
premium=[]
clientes=[]
for c in range(5):
    nome=input('digite seu nome: ')
    valor=input('digite o valor do seu pedido: ')
    try:
        pedido=int(valor)
        if pedido <30:
            economicos.append(nome)
            situacao='Pedido Econômico 🟢'
        elif pedido >=30 and pedido <=80:
            normais.append(nome)
            situacao='Pedido Normal 🟡'
        else:
            premium.append(nome)
            situacao='Pedido Premium 🔥'
        clientes.append(f' {nome} R${pedido} {situacao}')    
    except ValueError:
        print('erro por favor digite o pedido corretamente')
    os.system('cls')    
for index,cliente in enumerate(clientes):
    print(f'cliente {index+1} {cliente}')  
print(f'economicos: {economicos} ')    
print(f'normais: {normais} ')
print(f'premium: {premium}')        

