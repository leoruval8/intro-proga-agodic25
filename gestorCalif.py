import math
print("Bienvenido al gestor de calificaciones.")
print("1. Calcular promedio.")
print("2. Calcular calificación final.")
print("3. Mostrar mayor calificación y menor.")
print("4. Verificar si el alumno aprobó.")

opcion = input("Elige una opción: ")

if opcion == "1":
    parcial1 = float(input("Ingresa la calificación del primer parcial: "))
    parcial2 = float(input("Ingresa la calificación del segundo parcial: "))
    parcial3 = float(input("Ingresa la calificación del tercer parcial: "))
    promedio = (parcial1 + parcial2 + parcial3)/3
    print(f"El promedio de tu calificación es: {promedio:.2}")

elif opcion == "2":
    parcial1 = float(input("Ingresa la calificación del primer parcial: "))
    ponde1erParcial = float(input ("Ingresa la ponderación del primer parcial (ejemplo: 30% poner .3): "))
    parcial2 = float(input("Ingresa la calificación del segundo parcial : "))
    ponde2doParcial = float(input ("Ingresa la ponderación del segundo parcial  (ejemplo: 30% poner .3): "))
    parcial3 = float(input("Ingresa la calificación del tercer parcial: "))
    ponde3erParcial = float(input("Ingresa la ponderación del tercer parcial  (ejemplo: 30% poner .3) : "))
    califFinal = (parcial1*ponde1erParcial) + (parcial2*ponde2doParcial) + (parcial3*ponde3erParcial)
    print(f"Tu calificación final es: {califFinal:.2}")

elif opcion == "3":
    parcial1 = float(input("Ingresa la calificación del primer parcial: "))
    parcial2 = float(input("Ingresa la calificación del segundo parcial: "))
    parcial3 = float(input("Ingresa la calificación del tercer parcial: "))
    print("Tu mayor calificación es: ")
elif opcion == "4":
    parcial1 = float(input("Ingresa la calificación del primer parcial: "))
    parcial2 = float(input("Ingresa la calificación del segundo parcial: "))
    parcial3 = float(input("Ingresa la calificación del tercer parcial: "))
    promedio = (parcial1 + parcial2 + parcial3)/3
    if promedio >= 7:
        print("Aprobado.")
    elif promedio < 7 :
        print("Rerpobado.")

else:
    print("Opción incorrecta")

