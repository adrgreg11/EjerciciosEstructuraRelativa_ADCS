#Mostrar en pantalla los N primero número primos. Se pide por teclado la cantidad de números primos que queremos mostrar

cantidad = int(input("¿Cuántos números primos quieres mostrar? "))
numero = 2
mostrados = 0

while mostrados < cantidad:
    primo = True

    for divisor in range(2, numero):
        if numero % divisor == 0:
            primo = False
            break

    if primo:
        print(numero)
        mostrados += 1

    numero += 1