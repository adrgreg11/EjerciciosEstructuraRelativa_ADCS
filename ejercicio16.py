#Una empresa les paga a sus empleados con base en las horas trabajadas en la semana. Realice un algoritmo para determinar el sueldo semanal de N trabajadores y, además, calcule cuánto pagó la empresa por los N empleados.

n = int(input("¿Cuántos empleados hay? "))
total_empresa = 0

for i in range(n):
    horas = float(input("Horas trabajadas: "))
    pago_hora = float(input("Pago por hora: "))

    sueldo = horas * pago_hora
    print("Sueldo semanal:", sueldo, "€")

    total_empresa += sueldo

print("Total pagado por la empresa:", total_empresa, "€")