# Referencia: documentos, UI y datos

## Documentos
- A: sección completa, con sus encabezados, ejemplos y tono.
- B: mismo contenido dentro del documento, con numeración, estilo y referencias cruzadas intactos.
- Defectos: huecos, contradicción entre secciones, estilo mezclado, ejemplos que cambian de nombre.

## UI
- A: componente accesible, contraste y foco correctos, tamaño propio.
- B: mismo componente con los **tokens del sistema**, no estilos duplicados.
- Defectos: contraste roto al cambiar de tema, foco perdido, responsive roto, botones solapados, icono plano sobre superficie curva/transparentada.

## Datos / pipelines
- A: etapa produce esquema válido y tipos esperados.
- B: esquema aguas abajo intacto, nulos y claves primarias controlados.
- Defectos: tipo cambiado, nulos nuevos, ids duplicados, orden no determinista, métricas que desaparecen del dashboard.

## Regla común
La parte conserva su **contrato**; el todo aporta **contexto**. Si para integrar hay que romper el contrato, el contrato de integración está mal: arregla el adaptador, no la pieza.