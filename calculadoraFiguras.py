#from math import * #Nos importamos toda la librería
#from math import sqrt, pi #aquí importamos la función de raíz cuadrada y el valor de pi
from math import pi #importamos solo el valor de la constate pi

print("---- Bienvenida a mi Calculadora de Figuras ---")
print("Menú de figuras:")
print("1. Cubo")
print("2. Prisma")
print("3. Pirámide")
print("4. Cilindro")
print("5. Cono")
print("6. Esfera")

figura = input("Figura: ")

print("Menú de opciones:")
print("1. Calcular el área")
print("2. Calcular el volumen")
print("3. Calcular ambos")
print("4. Salir")

opcion =  input("Opción (1-4) ")

if opcion == "1": #Controla qué quiere el usuario calcular
    if figura == "1": # Este if anidado controla la figura para calcular el área
        lado = float(input("Lado (cm): "))
        areaCubo = 6*lado**2
        print(f"El área del cubo es: {areaCubo:.2}")
    elif figura == "2":
        if figura == "2":
            baseA = float(input("Base de abajo (cm²):"))
            baseB = float(input("Base de arriba (cm²):"))
            h = float(input("Altura (cm)"))
            areaPrisma = 2*baseA+baseB*h
            print(f"El área del prisma es:  {areaPrisma:.2}")
    elif figura == "3":
        if figura == "3":
            areaBase = float(input("Área de la base (cm²):"))
            perimetroBase = float(input("Perimetro de la base(cm):"))
            alturaDeCara = float(input("Altura de una de las caras(cm):"))
            areaPirámide = areaBase + perimetroBase*alturaDeCara/2
            print(f"El área de la pirámide es: {areaPirámide:.2}")
    elif figura == "4":
        if figura == "4":
            radio = float(input("Radio del cilindro (cm):"))
            h = float(input("Altura (cm):"))
            areaCilindro = 2*pi*radio*(radio+h)
            print(f"El área del cilindro es: {areaCilindro:.2}")
    elif figura == "5":
        if figura == "5":
         radio = float(input("Radio (cm):"))
         g = float(input("altura del cono desde el perimetro de la base hasta la punta del cono (cm):"))
         areaCono = pi*radio*(radio*g)
         print(f"El área del cono es: {areaCono:.2}")
    elif figura == "6":
        if figura == "6":
            radio = float (input("Radio (cm): "))
            areaEsfera = 4*pi*radio**2
            print(f"El área de la esfera es de: {areaEsfera:.2}")
    else:
        print("No conozco esa figura. ")
elif opcion == "2":
    if figura == "1": # Este if anidado controla la figura para calcular el volumen.
        lado = float(input("Lado (cm): "))
        volumenCubo  = lado**3
        print(f"El volumen del cubo es: {volumenCubo:.2}")
        #(:.2) Significa el numero de decimales que quieres que te muestre.
    elif figura == "2":
        if figura == "2": 
            baseA = float(input("Base de abajo (cm²):"))
            h = float(input("Altura (cm)"))
            volumenPrisma = baseA*h
            print(f"El volumen del prisma es:  {volumenPrisma:.2}")
    elif figura == "3":
         if figura == "3":
            areaBase = float(input("Área de la base (cm²):"))
            perimetroBase = float(input("Perimetro de la base(cm):"))
            alturaDeCara = float(input("Altura de una de las caras(cm):"))
            h = float(input("Altura de la figura (cm):"))
            volumenPiramide = 1/3*areaBase*h
            print(f"El volumen de la pirámide es: {volumenPiramide:.2}")
    elif figura == "4":
     if figura == "4":
      radio = float(input("Radio del cilindro (cm):"))
     h = float(input("Altura (cm):"))
     volumenCilindro = pi*radio**2*h
     print(f"El volumen del cilindro es: {volumenCilindro:.2}")
    elif figura == "5":
        if figura == "5":
         radio = float(input("Radio (cm):"))
         h = float(input("Altura (cm):" ))
         volumenCono = 1/3*pi*radio**2*h
         print(f"El volumen del cono es: {volumenCono:.2}")    
    elif figura == "6":
            if figura == "6":
             radio = float (input("Radio (cm): "))
            volumenEsfera = 4/3*pi*radio**3 
            print(f"El volumen de la esfera es de: {volumenEsfera:.2}")
    else:
        print("No conozco esa figura. ")
elif opcion == "3":
    if figura == "1": # Este if anidado controla la figura para calcular ambos.
        lado = float(input("Lado (cm): "))
        areaCubo = 6*lado**2
        print(f"El área del cubo es: {areaCubo:.2}")
        volumenCubo  = lado**3
        print(f"El volumen del cubo es: {volumenCubo:.2}")
    elif figura == "2":
            baseA = float(input("Base de abajo (cm²):"))
            baseB = float(input("Base de arriba (cm²):"))
            h = float(input("Altura (cm)"))
            areaPrisma = 2*baseA+baseB*h
            volumenPrisma = baseA*h
            print(f"El área del prisma es: {areaPrisma:.2} y el volumen del prisma es: {volumenPrisma:.2} ")
    elif figura == "3":
        if figura == "3":
         areaBase = float(input("Área de la base (cm²):"))
         perimetroBase = float(input("Perimetro de la base(cm):"))
         alturaDeCara = float(input("Altura de una de las caras(cm):"))
         h = float(input("Altura de la figura (cm)"))
        areaPirámide = areaBase + perimetroBase*alturaDeCara/2
        print(f"El área de la pirámide es: {areaPirámide:.2}")
        volumenPiramide = 1/3*areaBase*h
        print(f"El volumen de la pirámide es: {volumenPiramide:.2}")        
    elif figura == "4":
           if figura == "4":
            radio = float(input("Radio del cilindro (cm):"))
            h = float(input("Altura (cm):"))
            areaCilindro = 2*pi*radio*(radio+h)
            print(f"El área del cilindro es: {areaCilindro:.2}")
            volumenCilindro = pi*radio**2*h
            print(f"El volumen del cilindro es: {volumenCilindro:.2}")
    elif figura == "5":
        if figura == "5":
         radio = float(input("Radio (cm):"))
         g = float(input("altura del cono desde el perimetro de la base hasta la punta del cono (cm):"))
         h = float(input("Altura desde el centro de la base (cm): "))
         areaCono = pi*radio*(radio*g)
         print(f"El área del cono es: {areaCono:.2}")
         volumenCono = 1/3*pi*radio**2*h
         print(f"El volumen del cono es: {volumenCono:.2}")    
    elif figura == "6":
        if figura == "6":
            radio = float (input("Radio (cm): "))
            areaEsfera = 4*pi*radio**2
            print(f"El área de la esfera es de: {areaEsfera:.2}")
            volumenEsfera = 4/3*pi*radio**3 
            print(f"El volumen de la esfera es de: {volumenEsfera:.2}")
    else:
        print("No conozco esa figura. ")
elif opcion == "4":
    print("Hasta luego =)")
else:
    print("Opción incorrecta, adiós. =D")