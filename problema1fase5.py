def clasificar_compromiso(duracion, clics):
    """
    
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones):
    """
        """
    print("=" * 45)
    print("   INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 45)
    print(f"{'ID Cliente':<18} | {'Nivel de Compromiso'}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamada a la función que evalúa la lógica de negocio
        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<18} | {nivel}")

    print("=" * 45)

def main():
    # Matriz inicial con al menos 5 sesiones: [ID del Cliente, Duración (s), Número de clics]
    sesiones = [
        ["CLI-101", 240, 12],  # Cumple: Duración > 180 y Clics > 8 -> Alto
        ["CLI-102", 45, 5],    # Cumple: Duración < 60 -> Bajo
        ["CLI-103", 120, 6],   # Otro caso -> Medio
        ["CLI-104", 300, 2],   # Cumple: Clics < 3 -> Bajo
        ["CLI-105", 190, 9],   # Cumple: Duración > 180 y Clics > 8 -> Alto
        ["CLI-106", 150, 8]    # Otro caso -> Medio
    ]

    # Ejecución del módulo de reporte
    generar_informe(sesiones)

# Punto de entrada del programa
if __name__ == "__main__":
    main()
