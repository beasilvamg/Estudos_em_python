num = int(input("Digite um número: "))

operacoes = [("+", "Soma"), ("-", "Subitração"), ("*", "Multiplicação"), ("/", "Divisão")]

for sinal, nome in operacoes:
    print("\n")
    print(f"=== {nome} ===\n")
    for i in range(1, 11):
            if sinal == "+":
                resultado = num + i
            elif sinal == "-":
                resultado = num - i
            elif sinal == "*":
                resultado = num * i
            elif sinal == "/":
                resultado = num / i
                print(f"{num:2} {sinal} {i} = {resultado:.2f}")
                continue

            print(f" {num} {sinal} {i:2} = {resultado}")