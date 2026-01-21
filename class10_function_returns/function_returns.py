def suma_con_rango(minimo, maximo):
    suma = 0
    for x in range(minimo, maximo + 1):
        suma += x
    return suma


resultado1 = suma_con_rango(1, 10)
print(f"Resultado de sumar de 1 a 10: {resultado1}")

resultado2 = suma_con_rango(20, 30)
print(f"Resultado de sumar de 20 a 30: {resultado2}")


resultado = suma_con_rango(1, 10)
print(f"El resultado es {resultado}")


primera_suma = suma_con_rango(1, 10)
segunda_suma = suma_con_rango(primera_suma, primera_suma + 10)
print(f"La segunda suma es: {segunda_suma}")
