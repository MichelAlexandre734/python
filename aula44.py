"""
Iterável -> str, range, etc (__iter__)
Iterador -> quem sabe entregar um valor por vez
next -> me entregue o próximo valor
iter -> me entregue seu iterador
"""
texto='michel'
itarador=iter(texto)
while True:
   try:
      print( next(itarador))
   except StopIteration:
      break  
   