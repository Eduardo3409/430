# Programa para calcular el promedio ponderado y estado del alumno

print("=== SISTEMA DE CALIFICACIONES DE LA ASIGNATURA ===")

# 1. Entrada de datos y Reto Extra (Validación)
try:
    parcial1 = float(input("Ingresa la calificación del Primer Parcial (0-10): "))
    if parcial1 < 0 or parcial1 > 10:
        print("Error: La calificación debe estar estrictamente entre 0 y 10.")
        exit()  # Termina el programa inmediatamente
        
    parcial2 = float(input("Ingresa la calificación del Segundo Parcial (0-10): "))
    if parcial2 < 0 or parcial2 > 10:
        print("Error: La calificación debe estar estrictamente entre 0 y 10.")
        exit()
        
    parcial3 = float(input("Ingresa la calificación del Tercer Parcial (0-10): "))
    if parcial3 < 0 or parcial3 > 10:
        print("Error: La calificación debe estar estrictamente entre 0 y 10.")
        exit()

except ValueError:
    print("Error: Por favor, ingresa un número válido.")
    exit()

# 2. Cálculo del promedio ponderado
# Nota: Como la descripción no especifica porcentajes, asumiremos pesos iguales (33.33% cada uno).
# Si tu institución usa pesos como 30%, 30% y 40%, puedes cambiar la fórmula.
promedio = (parcial1 + parcial2 + parcial3) / 3

print("\n--- RESULTADOS ---")
print(f"Promedio final: {promedio:.2f}")

# 3. Estructura if-elif-else para determinar el estado
# (Ajusta los rangos numéricos según la normativa exacta de tu escuela)
if promedio >= 7.0:
    print("Estado: APROBADO")
elif promedio >= 6.0 and promedio < 7.0:
    print("Estado: ACREDITADO CON CONDICIONES")
else:
    print("Estado: REPROBADO")