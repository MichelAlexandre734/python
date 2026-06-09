"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""
# try:
#     numero=input('digite um numero:')
#     numero_int=int(numero)
#     if numero_int %2==0:
#         print('par')
#     else:
#         print('impar')
# except:
#     print('erro digite apenas numeros')            
    

    
"""



Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.

"""
# horario=int(input('digite um horario'))
# if horario <0 or horario <=11:
#     print('bom dia')
# elif horario==12 or horario ==17:
#     print('boa tarde')
# else:
#     print('boa noite')        



"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 

"""
nome=input('digite seu nome')
if len(nome ) <=4:
    print('seu nome é curto')
elif len(nome) >4 and len(nome)<=6:
    print('seu nome é normal')
else:
    print('seu nome é muito longo')        
     