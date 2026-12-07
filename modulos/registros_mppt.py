"""Módulo de consulta segura de registros del controlador Phocos MPPT."""

MAX_CONSULTAS_SESION = 5

REGISTROS_MPPT = {
    "0x10": {
        "register_name": "Voltaje del Arreglo FV",
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "unit": "V",
        "system_flag": True,
    },
    "0x11": {
        "register_name": "Corriente de Carga de Batería",
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "unit": "A",
        "system_flag": True,
    },
    "0x15": {
        "register_name": "Estado del Relevador de Salida",
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "unit": "A",
        "system_flag": False,
    },
}

INDICE_NOMBRES_MPPT = {
    "voltaje del arreglo fv": "0x10",
    "pv_array": "0x10",
    "corriente de carga de bateria": "0x11",
    "corriente de carga de batería": "0x11",
    "battery": "0x11",
    "estado del relevador de salida": "0x15",
    "load_relay": "0x15",
}


def consultar_registro_seguro(criterio_busqueda: str) -> dict | None:
    """Consulta un registro MPPT por dirección hexadecimal o nombre con .get().

    Args:
        criterio_busqueda: Dirección hex (ej. '0x10') o nombre del registro.

    Returns:
        Diccionario con los atributos del registro o None si no existe.
    """
    entrada = criterio_busqueda.strip().lower()
    clave_hex = INDICE_NOMBRES_MPPT.get(entrada, entrada)
    datos = REGISTROS_MPPT.get(clave_hex)

    if datos is None:
        print(
            f"[ALERTA CONTROLADA] Registro '{criterio_busqueda}' no hallado. "
            "Excepción KeyError prevenida mediante .get()."
        )
        return None

    estado_txt = "ACTIVO" if datos.get("system_flag", False) else "INACTIVO"
    print(
        f"[OK] {clave_hex.upper()} | {datos.get('register_name')} | "
        f"Origen: {datos.get('hardware_source')} | "
        f"Máx: {datos.get('max_safe_value')} {datos.get('unit')} | "
        f"Estado: {estado_txt}"
    )
    return datos
