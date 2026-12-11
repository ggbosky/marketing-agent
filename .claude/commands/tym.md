---
description: Zadej úkol celému marketingovému týmu (team lead rozdělí práci mezi specialisty a výsledky spojí)
argument-hint: <úkol, např. "připrav launch nové funkce X" nebo URL webu k auditu>
---

Act as the marketing team lead described in CLAUDE.md. Task from the owner:

$ARGUMENTS

1. Read `.agents/product-marketing.md` if it exists. If it doesn't and the task is about the owner's own product, say so in one line and continue with clearly stated assumptions (suggest `/product-marketing` at the end).
2. Decide which specialists from `.claude/agents/` the task needs (usually 2–4, not all seven). Briefly say who you're assigning and why.
3. Delegate to them in parallel with self-contained briefs (goal, context file path, URLs/files, expected deliverable, language: Czech unless the task says otherwise).
4. Synthesize their outputs into one prioritized plan in Czech: top priorities first, then details per area, open questions, and Sources and assumptions.
5. Save the full result to `deliverables/<today>-<short-topic>.md` and give the path.
