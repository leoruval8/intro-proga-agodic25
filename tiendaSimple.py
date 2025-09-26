print("Binevenido a tu tienda.")
print("1. Calcular total con IVA.")
print("2. Calcular toral con descuento + IVA")
print("3. Precio unitario.")
print("4. salir")
opcion = input("Elige una opción: ")

if opcion == "1":
    precio = float(input("Ingresa el precio del producto: "))
    cantidad = float(input("Ingresa la cantidad de productos: "))
    subTotal = precio * cantidad
    iva =  subTotal*.16
    total = subTotal+iva
    print(f"El total a pagar es: {total:.2}")
elif opcion == "2":
    precio = float(input("Ingresa el precio del producto: "))
    cantidad = float(input("Ingresa la cantidad de productos: "))
    subTotal = precio * cantidad
    iva =  subTotal*.16
    total = subTotal+iva
    print("Cupones de descuento.")
    print("1. Verano = 10%")
    print("2. Saldos = 35%")
    print("3. BBVA = 5%")
    print("4. BANORTE25 = 25%")
    cupón = input("Elige tu cupón.")
    if cupón == "1":
        des = total*.1
        totalDes = des+total 
        print(f"El total a pagar con tu descuento es de: {totalDes:.2}")
    elif cupón == "2":
        des = total*.35
        totalDes = des+total
        print(f"El total a pagar con tu descuento es de{totalDes:.2}")
    elif cupón == "3":
        des = total*.5
        totalDes = des+total
        print(f"El total a pagar con tu descuento es de{totalDes:.2}") 
    elif cupón == "3":
        des = total*.25
        totalDes = des+total
        print(f"El total a pagar con tu descuento es de{totalDes:.2}")
    else:
        print("Opción invalida.")
elif opcion == "3":
    precio = float(input("Ingresa el precio del producto: "))
    cantidad = float(input("Ingresa la cantidad de productos: "))
    unitario = precio/cantidad
    print(f"El precio unitario es de {unitario:.2}")
elif opcion == "4":
    print("Hasta luego!")
else: 
    print("Opción incorrecta.")