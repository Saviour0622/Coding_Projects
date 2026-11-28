#Escribe un programa que genere y muestre dos números aleatorios:
#a que será entre el 5 y 15, y b que será entre 10 y 35.
#A continuación muestre
#el resultado de x redondeado a dos decimales, de la siguiente ecuación:

import random

a= random.randint(5,15)
b= random.randint(10,35)

x=((a*6)/(b-a))
print("el resultado es",round(x,2))

#Ejercicio 2:
#Escribe un programa que genere
#y muestre un número aleatorio entre el 1 y 500. }
#El programa debe mostrar si el número es múltiplo de 3 y de 5.
num= random.randint(1,500)
op= (num%3)
op2= (num%5)
print(num)
if op == 0 and op2 == 0:
    print("pues",num," es multiplo 3 y de 5")
else:
    print("nuh uh")

#Ejercicio 3:
#Escribe un programa que genere y muestre tres números
#aleatorios entre 1 y 20. El programa debe determinar cuál es el
#número mayor.

num= random.randint(1,20)
num2=random.randint(1,20)
num3= random.randint(1,20)
print("numero 1:",num)
print("numero 2:",num2)
print("numero 3:",num3)


if num > num2 and num > num3:
    print(num,"es el mayor")
elif num2 > num and num2> num3:
    print(num2,"es el mayor")
elif num3 > num and num3> num2:
    print(num3,"es el mayor")


#Ejercicio 4:
#Escribe un programa que pregunte al usuario que adivine un
#número entre el 1 y 10. Luego, genere un número aleatorio entre 1
#y 10 y determine si el usuario adivinó el número, o si su número
#era mayor o menor al aleatorio.

num = random.randint(1,10)
resp = int(input("Adivina un numero!!! recuerda que el 99% de gente para de hacer gambling justo antes de ganar!!!: "))
print("el numero era",num)
print("y tu repuesta fue",resp)
if resp == num:
    print("winner!!!")
else:
    print("LOSERRR")

if num > resp:
    print("En todo caso,",num,"fue el mayor")
elif resp > num:
    print("En todo caso,",resp,"fue el mayor")
elif resp == num:
    print(resp,"y",num,"son iguales")


#ejercicio 5
#sabiduria de la frau: hacer que la J,Q,K y A sean 11,12,13 y 1 pero que el valor de todos sean 10 excepto el A.
#se usuaria probablemente una condicional para cuando sea 11,12,13,1
#para que enseñen j,k,Q o A pero que internamente sean los numeros.

import random
import winsound
card= random.randint(1,13)
card2= random.randint(1,13)
if card == (11):
    print("la carta 1: J")
elif card == (12):
    print("la carta 1: Q")
elif card == (13):
    print("la carta 1: K")
elif card == (1):
    print("la carta 1: A")
else:
    print("la carta 1:",card)

if card2 == (11):
    print("la carta 2: J")
elif card2 == (12):
    print("la carta 2: Q")
elif card2 == (13):
    print("la carta 2: K")
elif card2 == (1):
    print("la carta 2: A")
else:
    print("la carta 2:",card2)

resul = (card+card2)
print("la suma es",resul)

card3= random.randint(1,13)
resul2= (card+card2+card3)
pregun = str(input("desea otra carta?: "))
if pregun == "si" :
    if card3 == (11):
        print("la carta 3: J")
    elif card3 == (12):
        print("la carta 3: Q")
    elif card3 == (13):
        print("la carta 3: K")
    elif card3 == (1):
        print("la carta 3: A")
    else:
        print("la carta 3:",card3)

    print("la suma seria:",resul2)
    if resul2 == (21):
        winsound.PlaySound("crowd_small_child.wav",winsound.SND_FILENAME)
    else:
        print("loserrrr")
        winsound.PlaySound("spongebob-sad-song.wav",winsound.SND_FILENAME)
elif pregun == "no":
    print("a ok")










