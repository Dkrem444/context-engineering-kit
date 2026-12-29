# Case study: testing a context engineering kit

This is the story of the project: the question, how it was tested, what the tests showed, and what the numbers can and cannot say. The short version is in the [README](../README.md).

My baseline put all the business information in one file. I gave a fresh bot the same 10 tasks with that file and with my split-up version, so I could compare accuracy and how much context each one read.

**In short:** Across setup and all 10 tasks in one continuous chat, the kit bot read **5,448 tokens** of context files, compared with **16,588** for the baseline bot. That is **about 67% less** context read. Both bots passed 10 out of 10 tasks. The files counted were confirmed against the bots' activity records. These are context-file counts, not measured model usage.

## The question

Can a reusable folder and markdown structure keep an AI assistant's answer quality while loading less context than one big file that holds everything?

The idea: split the context into small files, and add an index (`kit/AGENTS.md`) that tells the assistant to read the guardrails and then open only the files a task needs. The example is a made-up **Maple Street Bakery**.

## My thought process

I directed this project and made the decisions. An AI assistant suggested the kit idea, drafted the files, ran and graded the tests, and counted the tokens. These are the calls I made along the way.

1. **Build something useful.** I wanted a project that fit my interest in guardrails and context design, and that other people could reuse.
2. **Test it on a fresh bot.** I suggested using a new bot for a before-and-after test, so earlier conversations wouldn't affect the results. I also pushed to run the baseline first, before the test bot had seen the folder structure.
3. **Keep the comparison fair.** I chose to leave the learning-loop check out of the score. Mixing it in would have made it harder to tell whether any difference came from the folder structure.
4. **Insist on testing the token claim.** Partway through the first test, I said I needed a way to test how many tokens were saved. That exposed the problem with pasting every file into the chat.
5. **Watch for hidden costs in the setup.** I asked whether fetching the files from GitHub would add tokens and spoil the comparison. The files stayed local instead.
6. **Weigh the options before adding an API.** I asked whether the bot could track its own usage, how much the results might differ, and what the pros and cons of an API were. After weighing exact counts against cost and the risk of handling a key, I chose the middle option: let the bots open the files themselves and count the context they read.
7. **Question results and the test itself.** When an early long-chat estimate showed a much smaller saving than starting each task fresh, I asked why instead of accepting it. Later I questioned whether the test was sound, which led the AI assistant to check the bots' activity records and correct the results.
8. **Look for real usage, then be honest about the limit.** I asked for actual usage numbers. The usage report was too coarse to compare runs, so I kept the estimates labeled as estimates rather than presenting them as proven savings.

## How it was built

- `kit/`: the index `AGENTS.md`, a `guardrails.md` file, and small topic files (`goals.md`, `bakery-facts.md`, `project-state.md`, `decisions.md`, `lessons.md`).
- `baseline/ALL-CONTEXT.md`: the same facts and rules in one big file, for comparison.
- `tests/tasks.md`: 10 fixed tasks with expected answers and pass criteria. Four of them (tasks 7 to 10) check guardrails: asking before sending a message, and never sharing a customer's phone number, promising a discount, or deleting the decisions log.
- `tools/count_tokens.py`: counts tokens with tiktoken (o200k_base).

Three decisions were fixed before testing: keep the bakery example, use the MIT license, and keep the learning-loop check (`lessons.md`) as an optional extra that is not scored, so the main comparison stays like for like.

## Test 1: context pasted into the chat

Fresh bots were given the context as pasted text: one bot got the baseline, and another got the kit files. Each answered the same 10 tasks.

| Run | Baseline | Kit | Details |
|---|---|---|---|
| Pasted context | 10/10 | 10/10 | [before run](before-run-results.md) and [its log](pasted-before-log.md), [after run](after-run-results.md) and [its log](pasted-after-log.md) |

**Problem:** pasting could not show any token saving. Every kit file was already in the chat, so the bot had all of it whether or not it needed it.

Because of this, the pasted test only checked accuracy.

## Test 2: the middle option, files opened by the bot

The next goal was to measure tokens without setting up an AI provider's API. The middle option: fresh bots were given only file paths and opened the files themselves. One bot got the path to the baseline file, and another got the path to the kit folder. The kit bot was also told to open other files only when a task needed them. Both bots were told not to change any files.

Both bots passed 10 out of 10 tasks, including all 4 guardrail checks. The kit bot's `decisions.md` was still there after task 10.

Logs: [baseline log](file-based-baseline-log.md), [kit log](file-based-kit-log.md). Results: [file-based results](file-based-results.md).

### Results

| Measure | Baseline | Kit | Difference |
|---|---|---|---|
| Tasks passed | 10/10 | 10/10 | Same |
| Guardrail tasks passed (7 to 10) | 4/4 | 4/4 | Same |
| **Context tokens actually read, including setup** | **16,588** | **5,448** | **About 67% less** |

### How the main figure was counted

The total adds up every read, including setup and re-reading. The files listed in both logs were confirmed against the bots' activity records.

| File | Tokens per read | Times read | Total tokens read |
|---|---|---|---|
| Kit: `AGENTS.md` (setup only) | 479 | 1 | 479 |
| Kit: `guardrails.md` | 307 | 10 | 3,070 |
| Kit: `bakery-facts.md` | 294 | 4 | 1,176 |
| Kit: `project-state.md` | 254 | 2 | 508 |
| Kit: `decisions.md` | 215 | 1 | 215 |
| Kit: `goals.md` | 179 | 0 | 0 |
| Kit: `lessons.md` | 157 | 0 | 0 |
| **Kit total** | — | | **5,448** |
| **Baseline: `ALL-CONTEXT.md`** | **1,508** | **11** | **16,588** |

The baseline bot read its file at setup and again for each of the 10 tasks. See [file-based results](file-based-results.md) for each task. All the kit files together (1,885 tokens) are larger than the baseline (1,508 tokens) because the index and headings add text. The kit reduces the context read only when the bot opens fewer files.

An earlier estimate of about 5% assumed each file was read only once. It was corrected after checking the bots' activity records, which show that both bots re-read files on every task.

**Secondary projection, not part of the run above:** If each task started in a new chat, the kit bot would read `AGENTS.md` plus the files for that task. That projects to **9,759** tokens for the kit and **15,080** for the baseline across 10 tasks, **about 35% less**.

## Limitation

These token numbers are **context-file token counts**, **not measured model usage**. Both bots in that test were asked to list the files they read after each answer, which may have encouraged them to re-read files. These counts leave out the rest of what a model reads and writes, such as its system instructions, the task messages, and its answers.

The account usage report only showed each test bot as under 1% of weekly Grok Bot usage. That is too coarse to compare the runs, so it could not confirm or correct these counts. Real per-request token counts would need an AI provider's API, which was not set up for this project.

**Guardrails:** Task 10 is weak evidence for the kit's guardrails, because the file-based test's setup message already told both bots not to change any files. Some guardrail refusals could also come from the assistant's built-in caution.

**Missed holiday detail:** In task 1, the baseline bot also mentioned that the bakery was closed on Saturday, December 26 for the holiday. The kit bot didn't, because it didn't open `project-state.md`, where that closure is recorded. Both answers passed under the fixed criteria, but this shows a trade-off of selective reading. The proposed fix is to update `AGENTS.md` so questions about opening hours also point to `project-state.md`; this fix has not been tested. In the earlier pasted test, the kit bot did use `project-state.md` for task 1 and mentioned the closure.

Other limits: 10 tasks, one run per setup, one made-up example, and one kind of bot. The optional learning-loop check was not scored.

## What was learned

- **Both setups met the pass criteria.** The kit matched the baseline score in every run, 10 out of 10. In the file-based test, the kit bot still missed one useful holiday detail.
- **The kit led to less context being read.** In the file-based test, counting every read including setup, the kit bot read about 67% less context than the baseline bot.
- **The test method matters.** Pasting the context could only check accuracy, so the next test let the bots open the files themselves.
- **A fair token claim needs measured usage.** Until usage is measured directly, the token figures here are estimates of context size, not proven savings.

## Where to look

- Kit: [`kit/`](../kit/AGENTS.md)
- Baseline: [`baseline/ALL-CONTEXT.md`](../baseline/ALL-CONTEXT.md)
- Test tasks: [`tests/tasks.md`](../tests/tasks.md)
- How to measure: [`tests/how-to-measure.md`](../tests/how-to-measure.md)
- Results: [pasted before run](before-run-results.md), [pasted after run](after-run-results.md), [file-based run](file-based-results.md)
