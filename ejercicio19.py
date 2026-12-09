#Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que seleccionamos la opción de “Salir”.

opcion = ""

while opcion != "3":

    print("2. Mostrar un mensaje")
    print("3. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        print("¡Hola!")
    elif opcion == "2":
        print("Has elegido la opción 2")
    elif opcion == "3":
        print("Adiós")
    else:
        print("Opción incorrecta")