# Sistema Integrado de Monitoreo y Control Industrial en Python (Fase 5)

**Estudiante:** Andrea Carolina Cotes González  
**Curso:** Lenguajes Interpretados — Ingeniería Electrónica (UNAD)  
**Tutor:** Juan Manuel Aldana  

## Descripción del Proyecto
Repositorio institucional que integra, normaliza bajo el estándar **PEP 8** y valida los cuatro módulos desarrollados mediante la metodología de Aprendizaje Basado en Retos (ABR):

1. `modulos/presion_lazo.py`: Supervisión de presión en lazo industrial (umbral crítico `>= 45.0 PSI`).
2. `modulos/control_autoclave.py`: Control térmico jerárquico para autoclave con sensor **MAX31855** (parada de emergencia `> 130 °C` y guarda de seguridad de 25 ciclos).
3. `modulos/registros_mppt.py`: Mapa de registros hexadecimales del controlador solar **Phocos MPPT** (`0x10`, `0x11`, `0x15`) con consulta dual segura mediante `.get()`.
4. `modulos/alerta_sobrecorriente.py`: Detección de sobrecorriente en subestación (`> 25.0 A`) optimizada de búsqueda lineal O(N) a tabla hash `frozenset` O(1).

## Estructura del Repositorio
```text
├── README.md
├── main.py
└── modulos/
    ├── __init__.py
    ├── presion_lazo.py
    ├── control_autoclave.py
    ├── registros_mppt.py
    └── alerta_sobrecorriente.py
```

## Resultados de Rendimiento de CPU (Módulo de Sobrecorriente)
* **Código original (`list`, O(N)):** `858.7038 µs` (`817 µs ± 5.11 µs` en `%timeit`)
* **Código optimizado (`frozenset`, O(1)):** `0.1148 µs` (`117 ns ± 11.7 ns` en `%timeit`)
* **Aceleración obtenida:** `7 479.9x` más rápido (`99.98 %` de reducción en tiempo de CPU)

## Ejecución
```bash
python main.py
```
