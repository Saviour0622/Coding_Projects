# Crea un programa que genere un número aleatorio
#entre 1 y 20. Luego, permite al usuario adivinar el número.
#El programa debe decir si la adivinanza es demasiado alta, demasiado baja o correcta.
#El usuario tendrá solo 7 oportunidades.
import random

num = random.randint(1,20)
print(num)
resp= int(input("ingrese un numero: "))
cont= 0
if resp == num:
    print("correcto")

while not resp == num:
    cont= cont+1
    if cont == 7:
        print("perdiste")
        break
    if resp > num:
        print("muy alto")
        resp= int(input("ingrese un numero: "))
    elif resp < num:
        print("muy baja")
        resp= int(input("ingrese un numero: "))
    if resp == num:
        print("correcto")
