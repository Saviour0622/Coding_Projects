#ejercicio 1
Materias = ["Matemática", "Lengua", "Ciencias", "Historia", "Informática"]
print("cantidad de materias:", len(Materias))

#ejercicio 2
Animales = ["perro", "gato", "conejo", "tortuga", "loro"]
userinput = input("ingrese un animal: ")
print("el animal", userinput, "se encuentra en el indice", Animales.index(userinput))

#ejercicio 3
Numeros = [4, 7, 2, 4, 9, 4, 7, 1]
number = int(input("ingrese un numero: "))
print("el numero", number, "aparece", Numeros.count(number),"veces")

#ejercicio 4
Participantes = ["Ana", "Luis", "Carlos", "María", "Pedro"]
deleted = Participantes.pop()
print(deleted)
print(Participantes)

#ejercicio 5
Productos = ["pan", "leche", "arroz", "queso", "huevos"]
userinput2 = input("ingrese el indice del producto")
deleted2 = Productos.pop(userinput2)
print(deleted2)
print(Productos)

#ejercicio 6
Tareas= ['Estudiar', 'Ordenar', 'Investigar', 'Practicar']
print("cantidad de tareas:", len(Tareas))
Tareas.clear()
print(Tareas)
print(len(Tareas))

#ejercicio 7
Calificaciones = [8.5, 6.7, 9.4, 7.8, 10.0, 5.9]
print(Calificaciones)
print(Calificaciones.sort())

#ejercicio 8
edades = []
for i in range(5):
    edades.append(input("ingrese la edad"))
else:
    print(edades)
    edades.sort(reverse=True)
    print(edades)

#ejercicio 9
Ruta = ["Casa", "Parque", "Biblioteca", "Colegio"]
print(Ruta)
Ruta.reverse()
print(Ruta)

#ejercicio 10
Videojuegos = ["Minecraft", "Roblox", "Fortnite", "Minecraft", "Mario Kart", "Minecraft"]
print(len(Videojuegos))
print(Videojuegos.count("Minecraft"))
print(Videojuegos.index("Fortnite"))
Videojuegos.sort()
print(Videojuegos)
Videojuegos.reverse()
print(Videojuegos)
deleted3 = Videojuegos.pop()
print(deleted3)
print(Videojuegos)


