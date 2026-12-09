#Una empresa les paga a sus empleados con base en las horas trabajadas en la semana. Para esto, se registran los días que trabajó y las horas de cada día. Realice un algoritmo para determinar el sueldo semanal de N trabajadores y además calcule cuánto pagó la empresa por los N empleados.

n = int(input("Número de empleados: "))
pago_hora = float(input("Pago por hora: "))
total = 0

for empleado in range(n):
    dias = int(input("Días trabajados: "))
    horas = 0

    for dia in range(dias):
        horas += float(input("Horas trabajadas ese día: "))

    sueldo = horas * pago_hora
    print("Sueldo semanal:", sueldo, "€")
    total += sueldo

print("Total pagado por la empresa:", total, "€")