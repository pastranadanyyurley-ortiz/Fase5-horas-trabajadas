# PROBLEMA 5: HORAS TRABAJADAS

# Matriz para almacenar los datos de los recursos
recursos = []


# Registrar los datos de los cuatro recursos
dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

for i in range(4):
    nombre = input("Ingrese el nombre del recurso: ")
    horas = []

    for dia in dias:
        cantidad = float(input("Horas trabajadas el " + dia + ": "))
        horas.append(cantidad)

    recursos.append([nombre] + horas)

# Funcion para calcular y clasificar las horas
def calcular_horas(recurso):
    total = sum(recurso[1:])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion
# Mostrar los resultados
print("\n--- REPORTE DE HORAS TRABAJADAS ---")

for recurso in recursos:
    total, clasificacion = calcular_horas(recurso)

    print("\nRecurso:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    
