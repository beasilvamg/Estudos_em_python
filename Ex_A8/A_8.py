#Importando a biblioteca math
from math import sqrt, ceil

num = float(input("Digite um número: "))

raiz = sqrt(num)

#math.ceil() arredonda um número para cima
#math.floor() arredonda um número para baixo
print(f"A raiz quadrada de {num} é igual a ", ceil(raiz))
