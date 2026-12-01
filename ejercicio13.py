#Una empresa tiene el registro de las horas que trabaja diariamente un empleado durante la semana (seis días) y requiere determinar el total de éstas, así como el sueldo que recibirá por las horas trabajadas.

horas_totales = 0

for dia in range(1, 7):
    horas = float(input("Horas trabajadas hoy: "))
    horas_totales += horas

precio_hora = float(input("Sueldo por hora: "))
sueldo = horas_totales * precio_hora

print("Horas trabajadas:", horas_totales)
print("Sueldo semanal:", sueldo, "euros")