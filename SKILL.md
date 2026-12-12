---
name: integridad-composicional
description: Evita que una parte bien hecha se degrade al meterla dentro de un todo, en CUALQUIER trabajo: código, funciones dentro de clases/repos, investigación con varias fuentes, documentos, interfaces, pipelines de datos y modelos 3D. Úsala siempre que entregues un resultado compuesto por partes, cuando pidas "haz X con Y dentro", al integrar piezas creadas por otros agentes, al revisar algo que "antes solo funcionaba mejor", o cuando haya que conservar detalle, citas, invariantes o estilo. Detecta y mide la pérdida de detalle por integración (PDI) y corrígela en la capa de integración, no recortando la pieza.
---

# Integridad composicional (anti-PDI, para todo tipo de trabajo)

## La condición

**PDI — pérdida de detalle por integración** (*integration-induced detail loss*): una parte pedida **sola** supera el umbral de calidad; la misma parte **integrada** en un conjunto baja de él, con defectos **relacionales** medibles. No es "la parte está mal hecha": es el **delta negativo causado por integrar**.

Es real y reproducible en todos los dominios. Ejemplos verificados: en código, el mismo método solo vs dentro de una clase (ClassEval: GPT-4-Turbo 67.5 → 38); en lenguaje, sub-pregunta correcta pero composición fallida (*compositionality gap* ~40 % en GPT-3, ChatGPT ~42.9 %, GPT-4 ~23.0 %); en imagen/3D, primitivas correctas que fallan al combinarse (*compositional collapse*, rendimiento submultiplicativo, flotantes e interpenetraciones); con más restricciones o contexto, caída de *instruction following* (FollowBench, GPT-4 HSR 84.7 → 61.9) y *lost in the middle* / *context rot*.

No hay nombre canónico único. PDI es un *coining* cómodo; lo más cercano verificado es **compositionality gap / compositional gap**, **compositional collapse + submultiplicative performance**, **catastrophic neglect**, **attribute binding failure**, **semantic leakage**, **attention dilution**, **lost in the middle**, **context rot** y, en 3D, fallos de **physical plausibility**. Marca siempre qué es evidencia y qué es inferencia.

**Causa mecánica (no excusa):** presupuesto de atención finito, competencia entre partes, contexto compartido, estado global ausente, y paste-and-pray en vez de interfaces. "Cada paso puede estar bien y el conjunto salir mal": es un problema de **estado**, no solo de capacidad.

## Regla de oro

**Construye la parte como artefacto propio con su presupuesto; intégrala mediante un contrato explícito; verifica la integración por separado. Corrige siempre en la capa de integración —nunca rebajes la pieza para que el todo "pase".**

## Cuándo usarla (disparadores)

- Código: "haz una clase con este método", microservicio con N módulos, feature dentro de un repo, refactor, tests de una pieza integrada.
- Investigación: informe con varias fuentes, capítulos, comparing options, literatura revisada; síntesis de subagentes.
- Documentos/UI/datos: plantilla con secciones, pantalla con componentes, pipeline con etapas, dashboard con métricas.
- 3D: asset detallado dentro de una escena (usa además la skill `modelado-3d-composicional`).
- Integración de trabajo de otros agentes, o revisión de "antes funcionaba mejor solo".

## Flujo en 6 pasos (genérico)

1. **Contrato antes de producir.** Escribe, por escrito y verificable: resultado esperado del todo, interfaces entre partes, invariantes de cada parte (lo que NO debe cambiar), umbrales (tests, citas, budgets, sizes) y criterios de aceptación. Sin contrato no hay calidad medible.
2. **Construye cada parte crítica como artefacto independiente**, con su propio presupuesto y su propia verificación. Si son independientes, usa **subagentes en paralelo**, uno por parte, con presupuesto acotado y contexto mínimo (contrato + recursos). Sin recursión.
3. **Verifica la parte aislada (A).** Guarda métricas: tests, salida, citas, cobertura, errores, tamaño, performs. La parte debe pasar **sola**.
4. **Integra con un contrato de unión, no pegando:** adaptadores, interfaces, imports, tokens de diseño, anclajes geométricos, esquemas de datos, estilo de citas, fuente única de verdad. Evita duplicar constantes y estado global; la parte conserva su forma, el todo le da contexto.
5. **Verifica la composición (B) con A/B.** La parte **no debe perder sus métricas** al integrarse; comprueba además los defectos relacionales (interfaces rotas, citas huérfanas, referencias sin fuente, estilos inconsistentes, colisiones, flotantes). Usa `scripts/ab_check.py`.
6. **Si algo falla, corrige la integración** (adaptador, orden, anclaje, contexto, verificación global), no la parte. Vuelve a medir y registra el delta.

El orquestador **posee la verificación global**: *models propose, harness decides*. Un check por parte no garantiza el todo.

## Invariantes típicos por dominio

| Dominio | Parte A (sola) | Integración B | Defectos relacionales a medir |
|---|---|---|---|
| Código | tests de la unidad pasan | tests de la unidad **siguen** pasando + tests de integración | signature rota, estado global, imports, duplicación, regresión de cobertura |
| Investigación | cada claim con fuente verificable | citas conservadas y conectadas al argumento | fuente huérfana, claim sin citar, resumen que pierde matiz, sobre-generalización |
| Documentos | sección completa y legible | mismo contenido + coherencia de formato/tono | encabezados rotos, estilo mezclado, huecos, contradicción entre secciones |
| UI | componente accesible y consistente | mismo componente con tokens del sistema | contraste, foco, responsive, duplicación de estilos |
| Datos | etapa produce esquema válido | esquema aguas abajo intacto | nulos nuevos, tipo cambiado, orden, id duplicado |
| 3D | zmin=0, sin flotantes, tris dentro de tope | pieza conserva **exactamente** sus tris y su anclaje | interpenetración, z-fighting, empotramiento, desalineación |

## Anti-patterns (señales de alarma)

- "Pégalo y ya": integrar sin adaptador ni test de unión.
- Recortar la parte para que el todo encaje (es PDI puro).
- Medir solo la parte o solo el todo; siempre A **y** B.
-dar por buena una síntesis porque "suena bien": exige trazabilidad a la fuente.
- Reescribir una pieza por un bug de integración (busca primero el contrato roto).
- Gastar todo el presupuesto en orquestación y dejar la verificación global sin hacer.
- Usar más agentes porque sí: conviene cuando las piezas son independientes; con estado compartido, a veces empeora.

## Verificación mínima

Antes de entregar un resultado compuesto, muestra con evidencia:

- [ ] Contrato escrito con invariantes y umbrales.
- [ ] Métricas A de la pieza aislada guardadas.
- [ ] Métricas B de la pieza integrada guardadas; **sin regresión** de las de A.
- [ ] Check relacional del todo (tests de integración, citas, esquema, geometría, estilo).
- [ ] Check global del entregable completo, ejecutado por el orquestador.
- [ ] `scripts/ab_check.py` con los dos JSON: PASS o lista de regresiones/defectos.

```bash
python scripts/ab_check.py metrics_solo.json metrics_integrado.json
```

Cada JSON: `{"name":"pieza","metrics":{"tests_pass":12,"citations":7,"tris":616},"defects":[]}`.

## Mitigaciones con soporte

Dividir y conquistar (prompt chaining con gates, least-to-most, plan-and-solve); subagentes con contexto aislado y resumen condensado (orchestrator-workers); verificación por pieza **y** composición (PRM > outcome; Self-Debug con ejecución); context engineering (token set mínimo y de alta señal, compactación, orden, control de distractores); "generate then compose" con contrato y estado global. Advertencias reales: dividir no basta si falta el estado global; votar/roles no sustituye al harness; verificar piezas no garantiza ensamblaje; los subagentes cuestan ~15× tokens y no siempre mejoran código con interdependencias.

## Referencias por dominio

Lee solo la relevante: `references/codigo.md`, `references/investigacion.md`, `references/entregables.md`, `references/modelado-3d.md`.

## Honestidad

Esta skill no elimina PDI: la vuelve **medible y corregible**. No existe una métrica universal ni evidencia de que cualquier receta única resuelva todos los casos. Registra siempre A/B, marca evidencia vs inferencia y no inventes cifras.