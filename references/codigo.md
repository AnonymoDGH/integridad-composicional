# Referencia: código

## Invariantes de una pieza de código
- La unidad (función, clase, módulo) pasa **sus propios tests aislada**.
- Firma, tipos, contrato de entrada/salida y errores se conservan al integrarla.
- Cobertura y comportamiento no bajan; no hay dependencias ocultas nuevas.

## Integración correcta
- El cuerpo se integra mediante **interfaces explícitas** (imports, inyección, adaptadores), no copiando código.
- Una sola fuente de verdad para constantes y configuración; nada de estado global para "facilitar" el pegado.
- Tests de integración comprueban el contrato entre piezas, no solo que "compila".

## Errores típicos de PDI en código
- Método correcto standalone, ///ClassEval 67.5→38/// al meterlo en una clase.
- Función que funciona en su archivo, rompe al integrarla por un nombre global o un import circular.
- Refactor que "arregla" el todo cambiando la semántica de la pieza.
- Tests de la pieza se desactivan para que el pipeline pase.

## Verificación
1. Guarda métricas A: `pytest` de la pieza, cobertura, lint, salida de ejemplo.
2. Integra; guarda métricas B: mismos tests **sin tocar**, más tests de integración.
3. `ab_check.py` con `{"metrics":{"tests_pass":..,"coverage":..}}`.
4. Revisa la cadena de dependencias y que no haya constantes duplicadas.

## Mitigaciones
Divide por módulos con contrato; subagente por módulo independiente; ejecuta tests por pieza y del todo; usa `least-to-most` y `plan-and-solve`; context engineering para no perder el prompt original entre tanto código.