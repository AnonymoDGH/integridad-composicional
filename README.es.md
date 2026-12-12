# integridad-composicional

**Una skill para agentes de código que evita que una pieza bien hecha se degrade al integrarla en el todo.**

Compatible con Claude Code, OpenCode y cualquier agente que soporte el estándar `SKILL.md` (Agent Skills).

> Idioma: **Español** · [English](README.md)

---

## El problema: PDI

Pides una función y sale perfecta. La metes en la clase y falla. Pides tres investigaciones impecables, las juntas en un informe y se pierden citas. Modelas una puerta detallada y al colocarla en el edificio flota o atraviesa la pared.

Eso es la **PDI — pérdida de detalle por integración** (*integration-induced detail loss*): la parte, evaluada sola, supera el umbral de calidad; integrada en un conjunto baja de él por defectos **relacionales** medibles. No es que la parte esté mal hecha: es el delta negativo que causa integrarla.

No es una impresión. Aparece de forma reproducible en benchmarks:

- En código, el mismo problema resuelto como método suelto vs. dentro de una clase (ClassEval: 67.5 → 38 en GPT-4-Turbo).
- En lenguaje, subpreguntas correctas con composición fallida (*compositionality gap*, Press et al.).
- Con más restricciones, cae el seguimiento de instrucciones (FollowBench: 84.7 → 61.9).
- En contexto largo, *lost in the middle* / *context rot*.

Los nombres académicos varían; el fenómeno es el mismo: **cada paso puede estar bien y el conjunto salir mal**.

## Qué hace la skill

Regla de oro:

> Construye la parte como artefacto propio con su presupuesto; intégrala mediante un contrato explícito; verifica la integración por separado. Corrige siempre en la capa de integración —nunca rebajes la pieza para que el todo "pase".

Flujo en 6 pasos:

1. **Contrato antes de producir**: interfaces, invariantes, umbrales y criterios de aceptación.
2. **Parte como artefacto independiente**, verificada aislada (subagentes en paralelo si son independientes).
3. **Métricas A** de la pieza sola: tests, citas, cobertura, tris…
4. **Integración con contrato de unión**: adaptadores, tokens, anclajes, esquema, fuente única de verdad.
5. **Métricas B** de la pieza integrada: sin regresión + check relacional del todo.
6. **Si falla, se arregla la integración**, no se recorta la pieza.

Incluye `scripts/ab_check.py`, que compara los dos JSON de métricas y devuelve PASS o FAIL:

```bash
python scripts/ab_check.py examples/metrics_solo.json examples/metrics_integrado.json
```

```
PIEZA: informe-x
DEFECTOS_RELACIONALES 0
REGRESIONES 0
PDI NO
RESULTADO PASS
```

## Contenido

```
integridad-composicional/
├── SKILL.md                  # la skill (se carga sola en el agente)
├── references/
│   ├── codigo.md
│   ├── investigacion.md
│   ├── entregables.md        # documentos, UI y datos
│   └── modelado-3d.md
├── scripts/
│   └── ab_check.py           # comparador A/B de métricas
├── evals/
│   ├── metodo-en-clase/
│   └── informe-multifuente/
└── examples/
    ├── metrics_solo.json
    └── metrics_integrado.json
```

## Instalación

### Claude Code

Skills personales (todas tus sesiones): `~/.claude/skills/`
Skills de proyecto (solo ese repo): `.claude/skills/`

**Opción 1 — pídeselo al agente.** Pega esto en Claude Code:

```text
Instala la skill "integridad-composicional" desde
https://github.com/AnonymoDGH/integridad-composicional

Pasos:
1. Crea ~/.claude/skills si no existe.
2. Clona el repo en ~/.claude/skills/integridad-composicional.
3. Verifica que existe SKILL.md y que su frontmatter dice:
   name: integridad-composicional
4. No edites SKILL.md ni references/.
5. Confírmame la ruta y cómo invocarla.
```

**Opción 2 — a mano.**

PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
git clone https://github.com/AnonymoDGH/integridad-composicional "$HOME\.claude\skills\integridad-composicional"
```

macOS / Linux:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/AnonymoDGH/integridad-composicional ~/.claude/skills/integridad-composicional
```

Claude Code la descubre al iniciar sesión y la carga sola cuando la tarea encaja con su descripción. Para forzarla: «usa la skill integridad-composicional».

### OpenCode

Global: `~/.config/opencode/skills/` · Proyecto: `.opencode/skills/`

```powershell
New-Item -ItemType Directory -Force "$HOME\.config\opencode\skills" | Out-Null
git clone https://github.com/AnonymoDGH/integridad-composicional "$HOME\.config\opencode\skills\integridad-composicional"
```

O pídeselo al agente: «Clona https://github.com/AnonymoDGH/integridad-composicional en ~/.config/opencode/skills/integridad-composicional y verifica que SKILL.md tenga name: integridad-composicional».

### Otros agentes

- **Con soporte de Agent Skills** (leen `SKILL.md`): copia la carpeta en su directorio de skills.
- **Sin soporte**: añade una línea a `AGENTS.md` o `CLAUDE.md`:

```md
- Skill `integridad-composicional`: lee `~/.config/opencode/skills/integridad-composicional/SKILL.md`
  antes de entregar cualquier resultado compuesto por partes (código, informes, UI, datos, 3D).
```

## Actualizar

```powershell
git -C "$HOME\.claude\skills\integridad-composicional" pull
```

## Cuándo se activa

- **Código**: función que pasa a método o clase, módulo dentro de un repo, refactor, tests de una pieza integrada.
- **Investigación**: informes multifuente, síntesis de subagentes.
- **Documentos, UI y datos**: secciones, componentes, pipelines.
- **3D**: piezas detalladas dentro de una escena.

También a mano: «aplica integridad-composicional a esto».

## Honestidad

La skill no elimina la PDI: la vuelve **medible y corregible**. No hay una métrica universal ni una receta que resuelva todos los casos; lo que hay es un contrato, una medición A/B y una regla: **se arregla la integración, no se recorta la pieza**.

## Licencia

MIT — ver [LICENSE](LICENSE).
