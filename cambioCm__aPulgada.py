# Paso 1: Solicitar al usuario las medidas de la pieza del mueble en cm
print("Por favor, ingrese las medidas de la pieza del mueble en cm:")
medidas_en_cm = float(input("Ingrese la medida en cm: "))

# Paso 2: Convertir las medidas de centímetros a pulgadas
medidas_en_pulgada = medidas_en_cm / 2.54

# Paso 3: Mostrar las medidas convertidas en pulgadas al usuario
print("Las medidas en pulgadas de la pieza ingresada son:", medidas_en_pulgada)