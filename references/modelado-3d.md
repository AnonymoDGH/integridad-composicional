# Referencia: modelado 3D

Para modelado 3D procedural usa la skill especializada **`modelado-3d-composicional`**, que contiene el contrato numérico (1 stud, base z=0, frente −Y, ≤18k tris/material, ≤8 materiales), el flujo de anclaje/curvatura y `scripts/verify_scene.py`.

Resumen para esta skill general:
- La geometría de la pieza integrada debe conservar **exactamente** sus tris frente a la standalone (A/B).
- Los defectos son relacionales: flotar, estar bajo tierra, atravesar, z-fighting, empotrarse, desalinearse.
- Un plano sobre un muro curvo **no está integrado**: generar superficie curva con `rt(z)`/`surf(da,z)`.
- Todo lo que sobresale necesita anclaje: portal, ménsulas, umbrales, corbels.
- Verificación sin visión: zmin, piezas bajo tierra, degeneradas, silueta alpha con 0 filas vacías.

Ejemplo medido en esta sesión: puerta standalone 616 tris; integrada en el faro, +616 (9128 → 9744); `Faro` con `ZMIN -0.004`, 0 bajo tierra, 0 degeneradas, 0 filas vacías, `NADA_FLOTANDO OK`.