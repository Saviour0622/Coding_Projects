#ejercicio 1
numsdecimales = []
for i in range(6):
    numsdecimales.append(float(input("ingrese un numero con decimales: ")))
    print((numsdecimales[i])*2)
#ejercicio 2

import random

for i in range(20):
    print("Aleatorio",str(i+1)+":",random.randint(1,100))

#ejercicio 3
numeros= []
for i in range(15):
    numeros.append(random.randint(1,50))
    print(numeros)
print(len(numeros))

#ejercicio 4
palabras = []
for i in range(5):
    palabras.append(input("ingrese una palabra: "))
    print(palabras[i])
    print(len(palabras[i]))
    print(palabras[i][:1])
    print(palabras[i][(len(palabras[i]))-1:])
#ejercicio 5
estudiant = []
for i in range(6):
    estudiant.append(str(input("ingrese el nombre del estudiante: ")))

print(estudiant)
print(len(estudiant))
for i in range(6):
    print("estudiante:", estudiant[i],"-", len(estudiant[i]),"letras")
#ejercicio 6

count= 1

while count <= 10:
    print("numero:", count, "cuadrado:", count**2)
    count= count+1

#ejercicio 7

num = int(input("ingrese un numero entre 1 y 20: "))
while num < 1 or num > 20:
    print("Número fuera del rango.")
    num =int(input("ingrese un numero entre 1 y 20: "))
else:
    print("numero acceptado:", str(num))
    print(len(str(num)))

#ejercicio 8
zero = 0
zerosum = float(input("ingrese un numero"))
count = 0
while zerosum != 0:
    zerosum = float(input("ingrese un numero"))
    zero = zero + zerosum
    count = count +1
else:
    print("suma total",zero)
    print("cantidad",count)
    print("promedio", (zero/count))

#ejercicio 9

tareas = []

tareasinquiry = input("ingrese una tarea: ")
while tareasinquiry != "FIN":
    tareas.append(tareasinquiry)
    tareasinquiry = input("ingrese una tarea: ")

else:
    print("Tareas registradas:",len(tareas))
countTareas = 0
while countTareas < len(tareas):
    print(tareas[countTareas], len(tareas[countTareas]),"caracters")
    countTareas = countTareas + 1
#ejercicio 10

numberRandom = random.randint(1,20)
guess = int(input("ingrese un numero: "))
guesses = []
while guess != numberRandom:
    if guess > numberRandom:
        print("menor")
    elif guess < numberRandom:
        print("mayor")
    guesses.append(guess)
    guess = int(input("ingrese un numero: "))
    print(numberRandom)

else:
   print("correcto wow")
   print(len(guesses))
   print(guesses)


