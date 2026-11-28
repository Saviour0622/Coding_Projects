#ejercicio 1
nomn = input("ingrese su nombre")
apellido = input("ingrese su apellido")
edad = str(input("ingrese su edad"))
curso = input("ingrese su curso")
paralelo = input("ingrese su paralelo")
print("Estudiante:",nombre,apellido)
print("curso:",curso,paralelo)
print("edad:",edad,"años")

#ejercicio2
nomn2 = input("ingrese su nombre")
apellido2 = input("ingrese su apellido")
edad2 = str(input("ingrese su edad"))
print(nomn2[:3]+apellido2[:3]+edad)

#ejercicio 3
nomn3 = input("ingrese su nombre")
nomn3Clean = (nomn3.strip()).title()
print(nomn3Clean)
print(nomn3Clean.upper())

#ejercicio 4
mensaje = "El estudiante debe entregar la tarea en Java antes del viernes."
mensajeNew= mensaje.replace("Java","Python")
print(mensajeNew)
print("Mensaje actualizado correctamente.")

#ejercicio 5
nomnComp = input("Ingrese su nombre completo")
nomnSplit = nomnComp.split()
print((nomnSplit[0][:1]).upper()+"."+(nomnSplit[0][:1]).upper())

#ejercicio 6
nomn6 = input("ingrese su nombre")
apellido6 = input("ingrese su apellido")
dominio6= input("ingrese su dominio")
print((nomn6[:1]+apellido6+dominio6).lower())
#ejercicio 7

correo = input("ingrese su correo:")
find= correo.find("@")
if find == -1:
    print("Correo inválido. Falta el símbolo @.")
else:
    print(correo[:find])
    print(correo[find+1:])

#ejercicio 8

archivo= input("ingrese el nombre del archivo:")

if archivo.endswith(".txt"):
    find2 = archivo.rfind(".")
    print(archivo[:find2]+".pdf")
else:
    print("archivo no valido")


#ejercicio 9

nombre_comp2 = input("ingrese su nombre completo")
nombre_comp2Split = nombre_comp2.split()
fecha = input("ingrese el año")
print("contraseña generada:",nombre_comp2Split[0][:3]+nombre_comp2Split[1][2:]+"@"+fecha)

#ejercicio 10
nombComp = str(input("Ingrese su nombre completo"))
Correo = str(input("Ingrese su correo"))
archivo2 = str(input("Ingrese el archivo"))
nombCompClean = (nombComp.strip()).title()
correoClean = Correo.lower()
dominioFind = Correo.find("@")
dominio= Correo[dominioFind+1:]
nombCompClean_split = nombCompClean.split()
if archivo2.endswith(".txt"):
    find2_2 = archivo2.rfind(".")
    archivo2Clean = (archivo2[:find2_2]+".pdf")
else:
    print("archivo no valido")
print("Resumen de inscripcion")
print("Nombre:",nombCompClean)
print("Iniciales:",nombCompClean_split[0][:1]+"."+nombCompClean_split[1][:1])
print("correo:",correoClean)
print("dominio:",dominio)
print("archivo final:",archivo2Clean)
