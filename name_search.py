#ejercicio 6
nombres = ["Ana", "Carlos", "Sofía", "Mateo", "Alejandra"]
userinput = input("ingrese un nombre")
userinput = userinput.title()
nombresJoined = " ".join(nombres)
if nombresJoined.find(userinput) != -1:
    print("el nombre esta en la lista")
    if len(userinput) < 5:
        print("El nombre tiene menos de 5 letras")
    elif len(userinput) > 5 and len(userinput) < 7:
        print("el nombre tiene entre 5 y 7 letras")
    elif len(userinput) > 7:
        print("el nombre tiene mas de 7 letras")
else:
    print("el nombre no esta en la lista")
    if len(userinput) < 5:
        print("El nombre tiene menos de 5 letras")
    elif len(userinput) > 5 and len(userinput) < 7:
        print("el nombre tiene entre 5 y 7 letras")
    elif len(userinput) > 7:
        print("el nombre tiene mas de 7 letras")

#ejercicio 7
import random
numerosRandom = []
for i in range(3):
    numerosRandom.append(random.randint(1,200))
print(numerosRandom)
promedio = ((numerosRandom[0] + numerosRandom[1]+ numerosRandom[2])/3)
print(len(promedio), "digitos")
if numerosRandom[0] > numerosRandom[1] and numerosRandom[0] > numerosRandom[2]:
    print("El numero mayor es", numerosRandom[0])
elif numerosRandom[1] > numerosRandom[0] and numerosRandom[1] > numerosRandom[2]:
    print("El numero mayor es", numerosRandom[1])
elif numerosRandom[2] > numerosRandom[1] and numerosRandom[2] > numerosRandom[0:
    print("el numero mayor es", numerosRandom[2]

#ejercicio 8
numerosRandom2 = []
for i in range(5):
    numerosRandom2.append(random.randint(1,200))
for x in numerosRandom2:
    if x % 5 == 0 and x % 3 == 0:
        print(x,"es multiplo de 3 y 5 al mismo tiempo")
    elif x % 5 == 0:
        print(x,"es multiplo de 5")
    elif x % 3 == 0:
        print(x," es multiplo de 3")
    else:
        print(x,"no es multiplo de 3 ni de 5")
#ejercicio9
asignaturas = ["Matemáticas", "Informática", "Física", "Inglés", "Historia"]
print("1."+asignaturas[0],"2."+asignaturas[1],"3."+asignaturas[2],"4."+asignaturas[3],"5."+asignaturas[4])
userinputAgain= input("Seleccione una, ingresando un numero entre 1 y 5")
if userinputAgain < 1 or userinputAgain > 5:
    print("error")
else:
    if

