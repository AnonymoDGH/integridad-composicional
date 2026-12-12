# Referencia: investigación

## Invariantes de una pieza de investigación
- Cada afirmación tiene **fuente verificable** y el matiz original sobrevive al resumen.
- La pieza (subpregunta, sección, hallazgo) es correcta **por sí sola**.

## Integración correcta
- El informe final conecta las piezas con un argumento explícito; las citas viajan con el claim.
- Compón con esquema: pregunta → hallazgos → síntesis → límites; no apiles resúmenes.
- Separa **evidencia**, **inferencia** y **coining**; marca los gaps.

## Errores típicos de PDI en investigación
- *Compositionality gap*: cada subpregunta bien, la compuesta mal (Press et al.; EMNLP 2026).
- Resumen de subagente que pierde la condición/el número y luego se usa como verdad.
- Fuentes que aparecen en notas pero no en el informe (citas huérfanas).
- Sobre-generalización al pasar de "este paper" a "la literatura dice".

## Verificación
1. Métricas A: nº de claims con fuente, citas primarias abiertas, notas por pregunta.
2. Métricas B: mismas citas presentes en el informe, cada claim trazable, contradicciones resueltas, límites explícitos.
3. `ab_check.py` con `{"metrics":{"claims_cited":..,"primary_sources":..}}` y `defects` para citas huérfanas.
4. Pregunta de control: ¿la conclusión depende de algo que solo estaba en una nota y no en el informe?

## Mitigación
Researcher por subtema en paralelo → notas con esquema fijo → report writer que sintetiza con trazabilidad → verificación del todo. No sustituyas la lectura de fuentes primarias por el resumen de otro agente.