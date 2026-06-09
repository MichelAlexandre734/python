"""
Faça um jogo para o usuário adivinhar qual
a palavra secreta.
- Você vai propor uma palavra secreta
qualquer e vai dar a possibilidade para
o usuário digitar apenas uma letra.
- Quando o usuário digitar uma letra, você 
vai conferir se a letra digitada está
na palavra secreta.
    - Se a letra digitada estiver na
    palavra secreta; exiba a letra;
    - Se a letra digitada não estiver
    na palavra secreta; exiba *.
Faça a contagem de tentativas do seu
usuário.
"""
# import os
# palavra_secreta='perfume'
# letras_acertadas=''
# numero0tentativas=0
# while True:
#     letr_digitada=input('digite uma letra')
#     numero0tentativas+=1
#     if len(letr_digitada) >1:
#         print('digite apenas uma letra')
#         continue
#     if letr_digitada in palavra_secreta:
#         letras_acertadas+=letr_digitada
#     palavra_formada=''    
#     for letra_secreta in palavra_secreta:
#         if letra_secreta in letras_acertadas:
            
#           palavra_formada+=letra_secreta
#           os.system('cls')
#     else:   
#         palavra_formada+='*'
#     print('palavra formada  ' ,palavra_formada)    
#     if palavra_formada==palavra_secreta:
#         print('VOCE GANHOU ! PARABENS!')
#         print('a palavra era  ' ,palavra_secreta)
#         print('tentativas ' , numero0tentativas)
#         letras_acertadas=''
#         numero0tentativas=0


salario_baixo = []
salario_medio = []
salario_alto = []
for f  in range(5):
    salario=input('digite o salario ')
    try:
        sal=int(salario)
        reajuste=sal +200
        if  reajuste <1500:
            salario_baixo.append(reajuste)
            print('Salário baixo 🔴')
        elif reajuste == 1500 or reajuste == 3000:
            salario_medio.append(reajuste)
            print('Salário médio 🟡')
        else:
            salario_alto.append(reajuste)
            print('Salário alto 🟢')    


    except:
        print('Digite um salário válido')    
