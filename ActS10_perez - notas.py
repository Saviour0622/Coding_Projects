nombre= str(input("ingrese el nombre: "))
materia= str(input("ingrese la materia: "))
nota1= int(input("ingrese la nota del primer quimestre: "))
nota2= int(input("ingrese la nota del segundo quimestre: "))
prom= (nota1+nota2)/2

if prom == 10:
    print(nombre,"su promedio final en",materia,"es de",prom,"y su estado academico esta sobresaliente.")
elif prom >= 8:
        print(nombre,"su promedio final en",materia,"es de",prom,"y su estado academico esta muy bueno.")
elif prom >= 7:
        print(nombre,"su promedio final en",materia,"es de",prom,"y su estado academico esta regular.")
elif prom >= 5:
        print(nombre,"su promedio final en",materia,"es de",prom,"y su estado academico esta mejorable.")
elif prom <= 4:
        print(nombre,"su promedio final en",materia,"es de",prom,"y su estado academico esta insuficiente.")




