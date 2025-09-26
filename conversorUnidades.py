import math
print("Bienvenido a tu conversor de unidades.")

print("1. Temperatura.")
print("2. Longitud.")
print("3. Masa.")
tipoMedida = input("¿Qué tipo de medida deseas convertir? ")

if tipoMedida == "1":
   print("1. Celsius a Fahrenheit.")
   print("2. Fahrenheit a Celsius.")
   unidadMedida = input("Elige una opción: ")
   if unidadMedida == "1":
       celsius = float(input("Ingresa los Celsius: "))
       F = 9/5*celsius+32
       print(f"Son {F:.2} grados Fahrenheit. ")
   elif unidadMedida == "2":
       fahrenheit = float(input("Ingresa los grados Farhrenheit: "))
       C = (fahrenheit-32)*5/9
       print(f"Son {C:.2} Celsius. ")
   else:
     print ("Opción incorrecta")
elif tipoMedida == "2":
    print("1. Metros a centímetros.")
    print("2. Centímetros a metros.")
    unidadMedida = input("Elige una opción: ")
    if unidadMedida == "1":
        metros = float(input("Ingresa los metros: "))
        cm = metros*100
        print(f"{metros} metros son {cm:.2} centímetros.")
    elif unidadMedida == "2":
        centimetros = float(input("Ingresa los centímetros: "))
        metros = centimetros/100
        print(f"{centimetros} centímetros son {metros:.2} metros.")
    else:
     print ("Opción incorrecta")
elif tipoMedida == "3":
    print("1. Kilos a gramos.")
    print("2. Gramos a kilos.")
    unidadMedida = input("Elige una opción: ")
    if unidadMedida == "1":
     kilo = float(input("Ingresa los kilogramos: "))
     gramos = kilo*1000
     print(f"{kilo} kilos son {gramos:.2} gramos.")
    elif unidadMedida == "2":
        gramo = float(input("Ingresa los gramos: "))
        kilo = gramo/1000
        print(f"{gramo} gramos son {kilo:.2} kilos.")
    else:
     print ("Opción incorrecta")
else: 
    print ("Opción incorrecta")