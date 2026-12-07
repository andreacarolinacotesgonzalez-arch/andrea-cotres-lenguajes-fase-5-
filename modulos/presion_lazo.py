"""Módulo de supervisión de presión en lazo industrial."""

UMBRAL_PRESION_CRITICA_PSI = 45.0


def verificar_presion(presion_psi: float) -> bool:
    """Evalúa la lectura del transductor de presión frente al umbral crítico.

    Args:
        presion_psi: Presión medida en libras por pulgada cuadrada (PSI).

    Returns:
        True si la presión alcanza o supera el umbral crítico.
    """
    print(f"Analizando transductor de presión ({presion_psi:.1f} PSI)...")
    es_critica = presion_psi >= UMBRAL_PRESION_CRITICA_PSI
    if es_critica:
        print("Estado crítico: Presión alta detectada en el lazo.")
    else:
        print("Estado nominal: Presión dentro de límites seguros.")
    return es_critica
