#Ler um valor em métros e exibir em centimetros e milimitros

metros = float(input("Digite um valor: "))

km = metros / 1000
hm = metros / 100
dam = metros / 10

dm = metros * 10
cm = metros * 100
mili = metros * 1000


print(f"Km: ", km)
print("hm: ", hm)
print("dam: ", dam)
print("dm: ", dm)
print("cm: ", cm)
print("mm: ", mili)