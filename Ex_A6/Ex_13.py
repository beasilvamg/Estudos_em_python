produto = float(input("Digite o valor do seu produto: R$ "))
DESCONTO = 0.15

desconto = produto *  DESCONTO

valor = produto - desconto

print(f"O valor do desconto sobre 15% é {desconto}. Pague apenas: R$ {valor:.2f}")
