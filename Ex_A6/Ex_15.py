# Escrever um programa que pergunte a quantidade de Km percorridos por um carro alugado
# e a quantidade de dias pelo qual ele foi alugado. Calcule o preço a pagar sabendo que
# carro cusra R$ 60,00 por dia e 0,15 Km rodados.

km = float(input("Digite a quantidade de Km que o carro percorreu: "))
dias = int(input("Digite a quantidade de dias que esteve alugado: "))

CUSTO_DIA = 60.00
KM_RODADO = 0.15

valor = (km * KM_RODADO) + (dias * CUSTO_DIA)

print(f"Valor a pagar: R$ {valor}")
