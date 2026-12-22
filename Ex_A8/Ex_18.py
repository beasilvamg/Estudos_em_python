from math import cos, tan, sin, radians

angulo = float(input("Digite um angulo: "))

conv_radianos = radians(angulo)

seno = sin(conv_radianos)
cosseno = cos(conv_radianos)
tangente = tan(conv_radianos)

print(f"O angulo digitado tem: \nO seno de: {seno:.2f}\nO coseno de: {cosseno:.2f}\nA tangente de: {tangente:.2f}")