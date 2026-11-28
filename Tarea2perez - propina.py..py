# Escribe tu código aquí :-)
costo= int(input("ingrese el costo de su comida"))
review= str(input("como estuvo el servicio?: "))

if review == "excelente":
    propina = (costo*0.20)
    print("su propina es",propina,".","El total es",costo+propina)
elif review == "buena":
    propina = (costo*0.15)
    print("su propina es",propina,".","El total es",costo+propina)
elif review == "regular":
    propina = (costo*0.10)
    print("su propina es",propina,".","El total es",costo+propina)
elif review == "mala":
    propina = (costo*0.5)
    print("su propina es",propina,".","El total es",costo+propina)

