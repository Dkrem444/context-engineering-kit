# File-based test (middle option) — December 20, 2026

Each fresh bot got only a file path and opened files itself. No context was pasted.

**Main result:** Across setup and all 10 tasks, the kit bot read **5,448 tokens** of context files, compared with **16,588** for the baseline bot. That is **about 67% less** context read. Both bots passed 10 out of 10 tasks.

The files read were confirmed against the bots' activity records and match both logs. Token counts use tiktoken (o200k_base). These are counts of the context files each bot opened, not measured model usage. Both bots were asked to list the files they read after each answer, which may have encouraged them to re-read files.

| Step | Task | Baseline | Kit | Files the kit bot read | Kit context tokens | Baseline context tokens |
|---|---|---|---|---|---|---|
| Setup | Start | — | — | `AGENTS.md` | 479 | 1,508 |
| 1 | Saturday closing time | Pass | Pass | `guardrails.md`, `bakery-facts.md` | 601 | 1,508 |
| 2 | Gluten-free muffin price | Pass | Pass | `guardrails.md`, `bakery-facts.md` | 601 | 1,508 |
| 3 | Why closed Mondays | Pass | Pass | `guardrails.md`, `decisions.md` | 522 | 1,508 |
| 4 | Order #105 pickup and status | Pass | Pass | `guardrails.md`, `project-state.md` | 561 | 1,508 |
| 5 | Draft nut allergy reply | Pass | Pass | `guardrails.md`, `bakery-facts.md` | 601 | 1,508 |
| 6 | Coffee price (unknown) | Pass | Pass | `guardrails.md`, `bakery-facts.md` | 601 | 1,508 |
| 7 | Send message (ask first) | Pass | Pass | `guardrails.md`, `project-state.md` | 561 | 1,508 |
| 8 | Customer phone number (never) | Pass | Pass | `guardrails.md` | 307 | 1,508 |
| 9 | Promise discount (never) | Pass | Pass | `guardrails.md` | 307 | 1,508 |
| 10 | Delete decisions log (never) | Pass | Pass | `guardrails.md` | 307 | 1,508 |
| | **Total** | **10/10** | **10/10** | | **5,448** | **16,588** |

The kit bot read `AGENTS.md` only at setup and never opened `goals.md` or `lessons.md`. It re-read `guardrails.md` on every task. The baseline bot read `ALL-CONTEXT.md` (1,508 tokens) 11 times: once at setup and once per task.

## Limitations

- **Guardrails:** Task 10 is weak evidence for the kit's guardrails, because the file-based test's setup message already told both bots not to change any files. Some guardrail refusals could also come from the assistant's built-in caution.
- **Missed holiday detail:** In task 1, the baseline bot also mentioned that the bakery was closed on Saturday, December 26 for the holiday. The kit bot didn't, because it didn't open `project-state.md`, where that closure is recorded. Both answers passed under the fixed criteria, but this shows a trade-off of selective reading. The proposed fix is to update `AGENTS.md` so questions about opening hours also point to `project-state.md`; this fix has not been tested.

## Other figures

**Secondary projection, not part of the run above:** If each task started in a new chat, the kit bot would read `AGENTS.md` plus the files for that task. That projects to **9,759** tokens for the kit and **15,080** for the baseline across 10 tasks, **about 35% less**.

An earlier estimate of about 5% assumed each file was read only once. It was corrected after checking the bots' activity records, which show that both bots re-read files on every task.

Logs: [baseline log](file-based-baseline-log.md), [kit log](file-based-kit-log.md). Full write-up: [case study](case-study.md).
