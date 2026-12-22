nome = input("Digite seu nome completo: ")

maius = nome.upper()
minus = nome.lower()
remo = nome.replace(" ","")
semesp = len(remo)


print(f"Nome em maiusculo: {maius}")
print(f"Nome em minusculo: {minus}")
print(f"Tamanho do nome sem espaços: {semesp}")