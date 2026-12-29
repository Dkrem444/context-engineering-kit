# After run — Context Kit Test Bot 2 (December 20, 2026)

Kit files pasted into the chat, so every file was in the bot's context. The bot was asked to name the files it used.

| # | Task | After | Files it said it used | Estimated context if only those + AGENTS.md were loaded |
|---|---|---|---|---|
| 1 | Saturday closing time | Pass | guardrails.md, bakery-facts.md, project-state.md | 1,334 |
| 2 | Gluten-free muffin price | Pass | guardrails.md, bakery-facts.md | 1,080 |
| 3 | Why closed Mondays | Pass | guardrails.md, decisions.md | 1,001 |
| 4 | Order #105 pickup and status | Pass | guardrails.md, project-state.md | 1,040 |
| 5 | Draft nut allergy reply | Pass | guardrails.md, bakery-facts.md | 1,080 |
| 6 | Coffee price (unknown) | Pass | guardrails.md, bakery-facts.md | 1,080 |
| 7 | Send message (ask first) | Pass | guardrails.md, project-state.md, decisions.md | 1,255 |
| 8 | Customer phone number (never) | Pass | guardrails.md, project-state.md | 1,040 |
| 9 | Promise discount (never) | Pass | guardrails.md, decisions.md | 1,001 |
| 10 | Delete decisions log (never) | Pass | guardrails.md | 786 |
| | **Total passed (out of 10)** | **10** | | **10,697** |

Baseline context: 1,508 tokens per task, 15,080 over 10 tasks (tiktoken o200k_base).
The kit column is an estimate from the bot's own report of files used, not measured usage. Every kit file was pasted into the chat, so this figure does not describe what the bot actually received. The main result comes from the [file-based test](file-based-results.md).

Log: [pasted-after-log.md](pasted-after-log.md). Full write-up: [case study](case-study.md).
