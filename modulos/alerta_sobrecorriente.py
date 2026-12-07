"""Módulo optimizado O(1) de alertas por sobrecorriente en subestación."""

UMBRAL_SOBRECORRIENTE_A = 25.0
LECTURAS_BASE_A = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
HISTORIAL_CORRIENTE = frozenset(LECTURAS_BASE_A)


def verificar_alerta_sobrecorriente(
    valor_corriente: float,
    historial: frozenset[float] = HISTORIAL_CORRIENTE,
) -> bool:
    """Verifica existencia de lectura en O(1) y dispara alerta si > 25.0 A.

    Args:
        valor_corriente: Lectura de corriente en amperios.
        historial: Conjunto inmutable de lecturas registradas.

    Returns:
        True si la lectura existe en el historial, False en caso contrario.
    """
    existe = valor_corriente in historial
    if existe and valor_corriente > UMBRAL_SOBRECORRIENTE_A:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
            "EL VALOR SUPERA LOS LÍMITES"
        )
    return existe
