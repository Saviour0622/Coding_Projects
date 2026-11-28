#Ejercicio 1.

#Permita al usuario ingresar uno o varios números
#mientras ese número no sea 0 (cero). Si el usuario ingresa 0, el programa termina.

num=int(input("ingrese un numero"))
while not num == 0:
    num= int(input("ingrese un numero"))

#Ejercicio 2.

#Permita el usuario ingresar una clave,
#pero si no es la correcta debe pedirle
#que ingrese otra vez la clave y así hasta que
#el usuario ingrese la clave correcta que es “@somosCAH”,
#entonces mostrar un mensaje de bienvenida.

clave= str(input("ingrese su clave: "))
while not clave == "somosCAH":
    print("Intenta de nuevo")
    clave= str(input("ingrese su clave: "))
else:
    print("bienvenida")


#Ejercicio 3.

#Crea un programa que le permita al usuario ingresar dos números enteros.
#El segundo número debe ser mayor que el primero, si no es así,
#el programa debe solicitar al usuario que vuelva a ingresar el segundo número hasta que sea mayor.

number= int(input("ingrese un numero"))
number2= int(input("ingrese otro numero"))

while number2 < number:
    print("nuh uh, ingrese el segundo numero de nuevo")
    number2= int(input("ingrese el numero"))

#Ejercicio 4.

#Crea un programa que genere un número aleatorio entre el 1 y 10,
#luego pida al usuario que ingrese un número, sí es igual debe finalizar
#el programa y mostrar “Ganaste”, si no es igual puede pedir al usuario
#hasta 5 oportunidades caso contrario finalice el programa e indicar que “Perdiste”.
import random

import random

numb= random.randint(1,10)
guess= int(input("adivina un numero entre 1 y 10: "))
cont= 0
print(numb)
while not guess == numb:
    cont= cont+1
    if cont == (5):
        print("perdiste")
        break
    loser= str(input("quieres intentar de nuevo: "))
    if loser == "si":
        print("intentalo de nuevo")
        guess= int(input("adivina un numero entre 1 y 10: "))
    elif loser == "no":
        print("perdiste")
        break

else:
    print("ganaste")


#Ejercicio 5
#Realice el mismo programa anterior pero con otro bucle de repetición,
#es decir, si usaste while ahora usa for, y si usaste for ahora usa while.
numb2= random.randint(1,10)
cont2= 0
print(numb2)
for i in range(6):
    cont2= cont2+1
    if cont2 == 6:
        print("perdiste")
        break
    guess2= int(input("adivina un numero entre 1 y 10: "))
    if guess2 == numb2:
        print("ganaste")
        break
    elif guess2 != numb2:
        loser = str(input("quieres intentar de nuevo?: "))
        if loser == "si":
            print("intenta de nuevo")
        elif loser == "no":
            print("perdiste")
            break
