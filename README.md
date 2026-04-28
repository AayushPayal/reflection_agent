# Daily Reflection Tree

A deterministic end-of-day reflection tool. No LLM at runtime — pure tree traversal.

## Structure

```
/tree/
  reflection-tree.json    ← Full tree data (40+ nodes, 3 axes)
/agent/
  agent.py                ← Python CLI agent
/transcripts/
  persona-1-victor.md     ← Sample: Victor · Contribution · Altrocentric path
  persona-2-victim.md     ← Sample: Victim · Entitlement · Self-centric path
write-up.md               ← Design rationale
README.md                 ← This file
```

## Running the Agent

**Requirements:** Python 3.7+, no external dependencies.

```bash
cd agent
python agent.py
```

The agent loads `../tree/reflection-tree.json` automatically.

## How the Tree Works

### Node Types

| Type | Behaviour | User interaction |
|------|-----------|-----------------|
| `start` | Opens session | None — press Enter |
| `question` | Shows question + 3-5 options | Pick 1-4 |
| `decision` | Routes based on answer or axis tally | None — invisible |
| `reflection` | Shows reframe based on path | Press Enter |
| `bridge` | Transitions between axes | None — auto |
| `summary` | Full synthesis of the session | Press Enter |
| `end` | Closes session | None |

### State System

Every answer records a **signal** on the selected option:
```
axis1:internal  →  state.axis1.internal += 1
axis2:contribution → state.axis2.contribution += 1
```

Decision nodes check `axis.dominant` (whichever pole has the most tallies) and route accordingly.

### Interpolation

Reflection and summary nodes use `{NODE_ID.answer}` placeholders:
```
"You said '{A1_OPEN.answer}'. When something went wrong..."
→ "You said 'The day felt like it was working against me'. When something went wrong..."
```

### Summary Templates

The summary node contains a `summary_templates` object with 8 closing reflections — one for each combination of axis outcomes (`internal/external` × `contribution/entitlement` × `altro/self`).

## The Three Axes

| Axis | Spectrum | Psychology |
|------|----------|------------|
| 1 — Locus | Victim ↔ Victor | Rotter (1954), Dweck (2006) |
| 2 — Orientation | Entitlement ↔ Contribution | Campbell (2004), Organ (1988) |
| 3 — Radius | Self-centric ↔ Altrocentric | Maslow (1969), Batson (2011) |

## Tree Statistics

- **Total nodes:** 40
- **Question nodes:** 9 (3 per axis)
- **Decision nodes:** 6
- **Reflection nodes:** 9 (3 per axis)
- **Bridge nodes:** 2
- **Summary nodes:** 1
- **Start/End:** 2
- **Possible paths:** 16+ unique conversation paths
- **Closing templates:** 8 (one per axis combination)
