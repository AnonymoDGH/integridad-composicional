# integridad-composicional

**A skill for coding agents that keeps a well-built part from degrading when you integrate it into the whole.**

Compatible with Claude Code, OpenCode, and any agent that supports the `SKILL.md` standard (Agent Skills).

> Language: **English** · [Español](README.es.md)

---

## The problem: PDI

You ask for a function and it comes out perfect. You put it inside the class and it breaks. You commission three flawless research pieces, join them into one report, and citations disappear. You model a detailed door and, once placed in the building, it floats or clips through the wall.

That is **PDI — integration-induced detail loss**: the part, evaluated on its own, clears the quality bar; integrated into a whole, it drops below it because of measurable **relational** defects. It is not that the part is badly made: it is the negative delta caused by integrating it.

This is not a hunch. It shows up reproducibly in benchmarks:

- In code, the same problem solved as a standalone method vs. inside a class (ClassEval: 67.5 → 38 on GPT-4-Turbo).
- In language, correct sub-questions with failed composition (*compositionality gap*, Press et al.).
- With more constraints, instruction following drops (FollowBench: 84.7 → 61.9).
- In long context, *lost in the middle* / *context rot*.

The academic names vary; the phenomenon is the same: **every step can be right and the whole can still come out wrong**.

## What the skill does

Golden rule:

> Build the part as its own artifact with its own budget; integrate it through an explicit contract; verify the integration separately. Always fix the integration layer — never shrink the part so the whole "passes".

Six-step flow:

1. **Contract before producing**: interfaces, invariants, thresholds, and acceptance criteria.
2. **Part as an independent artifact**, verified in isolation (parallel subagents when independent).
3. **Metrics A** for the standalone part: tests, citations, coverage, tris…
4. **Integration through a join contract**: adapters, tokens, anchors, schema, single source of truth.
5. **Metrics B** for the integrated part: no regression + whole-level relational check.
6. **If it fails, fix the integration**, not the part.

It ships `scripts/ab_check.py`, which compares the two metrics JSON files and returns PASS or FAIL:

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

## Contents

```
integridad-composicional/
├── SKILL.md                  # the skill (agents load it automatically)
├── references/
│   ├── codigo.md
│   ├── investigacion.md
│   ├── entregables.md        # documents, UI and data
│   └── modelado-3d.md
├── scripts/
│   └── ab_check.py           # A/B metrics comparator
├── evals/
│   ├── metodo-en-clase/
│   └── informe-multifuente/
└── examples/
    ├── metrics_solo.json
    └── metrics_integrado.json
```

**Note:** the skill contents are written in Spanish. Agents read them without issue; ask your agent to reply in English if you prefer.

## Installation

### Claude Code

Personal skills (all your sessions): `~/.claude/skills/`
Project skills (that repo only): `.claude/skills/`

**Option 1 — ask the agent.** Paste this into Claude Code:

```text
Install the "integridad-composicional" skill from
https://github.com/AnonymoDGH/integridad-composicional

Steps:
1. Create ~/.claude/skills if it does not exist.
2. Clone the repo into ~/.claude/skills/integridad-composicional.
3. Verify SKILL.md exists and its frontmatter says:
   name: integridad-composicional
4. Do not edit SKILL.md or references/.
5. Confirm the path and how to invoke it.
```

**Option 2 — by hand.**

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

Claude Code discovers it when a session starts and loads it automatically when the task matches its description. To force it: "use the integridad-composicional skill".

### OpenCode

Global: `~/.config/opencode/skills/` · Project: `.opencode/skills/`

```powershell
New-Item -ItemType Directory -Force "$HOME\.config\opencode\skills" | Out-Null
git clone https://github.com/AnonymoDGH/integridad-composicional "$HOME\.config\opencode\skills\integridad-composicional"
```

Or ask the agent: "Clone https://github.com/AnonymoDGH/integridad-composicional into ~/.config/opencode/skills/integridad-composicional and verify that SKILL.md has name: integridad-composicional".

### Other agents

- **With Agent Skills support** (they read `SKILL.md`): copy the folder into their skills directory.
- **Without support**: add one line to `AGENTS.md` or `CLAUDE.md`:

```md
- Skill `integridad-composicional`: read `~/.config/opencode/skills/integridad-composicional/SKILL.md`
  before delivering any result composed of parts (code, reports, UI, data, 3D).
```

## Updating

```powershell
git -C "$HOME\.claude\skills\integridad-composicional" pull
```

## When it activates

- **Code**: a function moved into a method or class, a module inside a repo, a refactor, tests for an integrated part.
- **Research**: multi-source reports, subagent synthesis.
- **Documents, UI and data**: sections, components, pipelines.
- **3D**: detailed parts inside a scene.

You can also invoke it by hand: "apply integridad-composicional to this".

## Honesty

The skill does not eliminate PDI: it makes it **measurable and fixable**. There is no universal metric and no recipe that solves every case; what you get is a contract, an A/B measurement, and one rule: **fix the integration, do not shrink the part**.

## License

MIT — see [LICENSE](LICENSE).
