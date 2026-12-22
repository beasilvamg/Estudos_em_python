#Aprendendo sobre operadores aritimeticos
#Exemplo:

n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro número: "))

soma = n1 + n2 
subi = n1 - n2
div = n1 / n2
div_in = n1 // n2
mei_div = n1 % n2
mult = n1 * n2
expo = n1 ** n2

print(f"A soma de {n1} + {n2} é... {soma:20}!")
print(f"A SUBTRAÇÃO de {n1} - {n2} é ... {subi:<20}!")
print(f"A DIVISÃO de {n1} e {n2} é... {div_in:.2f}")
print(f"O RESTO da DIVISÃO de {n1} e {n2} é...", mei_div)
print(f"A MULTIPLICAÇÃO de {n1} e {n2} é... ", mult)
print(f"A EXPONENCIAÇÃO de {n1} e {n2} é... {expo:^20}!")