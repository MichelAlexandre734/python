# senha_salva='123456'
# senha_digitada=''
# repetiçao=0
# while senha_digitada !=senha_digitada:
#     senha_digitada=input(f'seu senja ({repetiçao}x)')
#     repetiçao+=1
# print(repetiçao)    
# print('aquele laço acima pode ter repetiçoes infinitas')  
texto='python'
novo_texto=''
for letra in texto:
    novo_texto+=f'*{letra}'
    print(novo_texto)  