from math import trunc

largura = float(input("Digite a largura da parede: "))
altura = float(input("Digite a altura da parde: "))

TINTA = 2.0

area = largura * altura

litros = area / TINTA

print(f"A area da parede é {area:.2f}.")
print(f"Vai ser necesario apenas", trunc(litros), "litro para pintar")

