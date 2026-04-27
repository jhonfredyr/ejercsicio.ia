
def calcular_nivel(python, matematicas):
    promedio = (python + matematicas) / 2
    return promedio

def evaluar(nivel, experiencia):
    if nivel >= 85 and experiencia == True:
        return "Acceso Total"
    elif nivel >= 70:
        return "Acceso Limitado"
    else:
        return "Acceso Denegado"

def sistema_ia(nombre, python, matematicas, experiencia):
    nivel = calcular_nivel(python, matematicas)
    resultado = evaluar(nivel, experiencia)

    print("Nombre:", nombre)
    print("Nivel:", nivel)
    print("Resultado:", resultado)

sistema_ia("Jhon", 90, 85, True)