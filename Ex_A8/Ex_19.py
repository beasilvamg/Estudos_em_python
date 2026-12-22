from random import choice 

"""alunos = [ "Maria", "Brenda", "Lucas", "Pedro" ]

apagar = choice(alunos)

print("O aluno escolhido para apagar o quadro foi: ", apagar)"""

a1 = input("Digite o nome dos aluno 1: ")
a2 = input("Digite o nome do aluno 2: ")
a3 = input("Digite o nome do aluno 3: ")

lista = [a1, a2, a3]

apagar = choice(lista)

print(f"O(A) aluno(a) escolhido(a) para apagar a lousa foi: {apagar}")