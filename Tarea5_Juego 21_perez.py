# Escribe un programa que simule el juego de 21.
#Suponga que las siguientes cartas son las que se debe sortear:
# 2,3,4,5,6,7,8,9,10,J,Q,K,A
#El programa debe generar dos cartas al azar,
#las cuales no deben ser iguales, y mostrar la suma de ambas.
#Luego, preguntar al usuario si desea generar otra carta
#que no debe ser igual a las dos primeras, si es así debe mostrar
#otra carta, y la suma de las tres cartas.

#Para la suma de las cartas considere
#que A vale 1 y que J, Q, K valen 10.
#Si la suma da 21 que reproduzca el sonido de ganaste
#caso contrario el sonido de perdiste.

import random
import winsound
card = random.randint(1,13)
card2 = random.randint(1,13)

while card == card2:
    card = random.randint(1,13)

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

while card == 11 or card == 12 or card == 13:
    card = 10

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

while card2 == 11 or card2 == 12 or card2 == 13:
    card2 = 10

resul = (card+card2)
print("la suma es",resul)


card3= random.randint(1,13)

while card3 == card or card3 == card2:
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
    while card2 == 11 or card2 == 12 or card2 == 13:
        card2 = 10
    print("la suma seria:",resul2)
    if resul2 == (21):
        winsound.PlaySound("crowd_small_child.wav",winsound.SND_FILENAME)
        print("winner!!")
    else:
        print("loserrrr")
        winsound.PlaySound("spongebob-sad-song.wav",winsound.SND_FILENAME)
elif pregun == "no":
    print("a ok")

