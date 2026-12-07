"""Sistema Integrado de Monitoreo y Control Electrónico Industrial."""

import timeit

from modulos.alerta_sobrecorriente import verificar_alerta_sobrecorriente
from modulos.control_autoclave import ejecutar_control_autoclave
from modulos.presion_lazo import verificar_presion
from modulos.registros_mppt import consultar_registro_seguro


def ejecutar_suite_integrada() -> None:
    """Ejecuta la validación integral de los cuatro módulos de planta."""
    print("=== 1. SUPERVISIÓN DE PRESIÓN EN LAZO ===")
    verificar_presion(48.5)

    print("\n=== 2. CONTROL TÉRMICO DE AUTOCLAVE (MAX31855) ===")
    ejecutar_control_autoclave(temperatura_inicial=110.0, max_ciclos=10)

    print("\n=== 3. AUDITORÍA DE REGISTROS PHOCOS MPPT ===")
    consultar_registro_seguro("0x10")
    consultar_registro_seguro("0x99")

    print("\n=== 4. ALERTAS DE SOBRECORRIENTE EN SUBESTACIÓN (O(1)) ===")
    verificar_alerta_sobrecorriente(30.2)
    tiempo_opt = timeit.timeit(
        stmt="verificar_alerta_sobrecorriente(12.8)",
        globals=globals(),
        number=10_000,
    )
    us_por_llamada = (tiempo_opt / 10_000) * 1_000_000
    print(f"Traza CPU módulo sobrecorriente: {us_por_llamada:.4f} µs/llamada")


if __name__ == "__main__":
    ejecutar_suite_integrada()
