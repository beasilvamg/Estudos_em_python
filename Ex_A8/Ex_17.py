from math import hypot

c_oposto = float(input("Digite comprimento do cateto oposto: "))
c_adjace = float(input("Digite o comprimento do cateto adjacente: ")) #

compri_hipo = hypot(c_oposto, c_adjace)

print(f"O valor da hipotenusa é: {compri_hipo:.2f}")