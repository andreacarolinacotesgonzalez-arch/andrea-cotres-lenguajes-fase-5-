"""Módulo de control térmico para autoclave de alimentos (Sensor MAX31855)."""

TEMP_PARADA_EMERGENCIA = 130.0
TEMP_MIN_ESTERILIZACION = 115.0
TEMP_MAX_ESTERILIZACION = 121.0
MAX_CICLOS_MUESTREO = 25


def ejecutar_control_autoclave(
    temperatura_inicial: float = 110.0,
    max_ciclos: int = MAX_CICLOS_MUESTREO,
) -> float:
    """Ejecuta el lazo jerárquico de control de temperatura con guarda física.

    Args:
        temperatura_inicial: Temperatura inicial simulada en °C.
        max_ciclos: Límite máximo de muestreos para evitar bucles infinitos.

    Returns:
        Temperatura final registrada al terminar el ciclo.
    """
    sistema_activo = True
    temperatura = temperatura_inicial
    ciclo = 0

    while sistema_activo and ciclo < max_ciclos:
        ciclo += 1
        print(f"Muestreo #{ciclo:02d} | T = {temperatura:5.1f} °C | ", end="")

        if temperatura > TEMP_PARADA_EMERGENCIA:
            print("ALERTA CRÍTICA: Parada de emergencia activada.")
            sistema_activo = False
        elif temperatura < TEMP_MIN_ESTERILIZACION:
            print("Estado: Calentando autoclave (Resistencia ON)")
            temperatura += 2.0
        elif TEMP_MIN_ESTERILIZACION <= temperatura <= TEMP_MAX_ESTERILIZACION:
            print("Estado: Fase estable de esterilización (Nominal)")
            temperatura += 1.0
        else:
            print("Estado: Enfriamiento activo (Válvula de alivio ON)")
            temperatura -= 3.0

    print("--- Ciclo de control térmico finalizado con éxito ---")
    return temperatura
