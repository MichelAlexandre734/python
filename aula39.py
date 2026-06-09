"""cauculadora com while"""
while True:
    numero_1=input('digite um numero: ')
    numero_2=input('digite outro numero')
    operador=input('diigite o operador (+-/*)')
    numeros_validos=None
    num_1=float(numero_1)
    num_2=float(numero_2)
    try:
        num_1=0
        num_2=0
       
        numeros_validos=True
    except:
        numeros_validos=None
    if numeros_validos is None:
        print('um dos  numeros so invalidos')
        continue
    operadores_permetidos='+-/*'
    if operador not in operadores_permetidos:
        print('operador invalido')
        continue
    if len(operador) >1:
        print('digite apenas um operador') 
        print('realizando a conta confira o resulrado abaixo')
        if operador == "+":
            print(num_1+num_2)
            
        elif operador == '-':
            print(num_1 - num_2)
           
        elif operador == '/':
            print(num_1/num_2)
            
        elif operador == '*':
            print(num_1*num_2)
       
    sair=input('quer sair? [s]im ').lower().startswith('s')
    
    if sair == True:
        break

   
