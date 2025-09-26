import math

saldo = 500.00

print("----Bienvenido a tu banco----")
print("1. Consultar su saldo.")
print("2. Retirar.")
print("3. Depositar.")
print("4. Salir. ")

opcion = input("¿Que deseas hacer? ")

if opcion == "1":
    print (f"\nTu saldo actual es: ${saldo:.2f}")
elif opcion == "2":
    dineroRetirarS = float(input("¿Que cantidad desea retirar?: "))
    dineroRetirar = float(dineroRetirarS)
    if dineroRetirar > saldo:
     print("Insuficiente saldo.")
    else: 
     saldo = saldo-dineroRetirar
     print(f"Tu saldo quedó en: {saldo:.2f}")
elif opcion == "3":
    depositarS = float(input("¿Cuanto desea depositar?: "))
    deposito = float(depositarS)
    saldo = saldo + deposito
    print(f"Tu saldo es de: {saldo:.2f}")
elif opcion == "4":
    print("Hasta Luego!")
else:
   print("Opción incrrecta.")