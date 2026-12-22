from random import shuffle

"""lista_alunos = ["Maria", "Brenda", "Lucas", "Pedro"]

random.shuffle(lista_alunos)


print("A ordem dos aluos que vão apresentar: ", lista_alunos)"""

a1 = input("Aluno 1: ")
a2 = input("Aluno 2: ")
a3 = input("Aluno 3: ")
a4 = input("Aluno 4: ")

lista = [a1, a2, a3, a4]

shuffle(lista)

print('A ordem dos alunos é essa: ', lista)