# Context Engineering Kit

A small, reusable way to organize the notes an AI assistant reads, plus a simple test to check whether that organization helps.

The example is a made-up **Maple Street Bakery**. The same structure can be reused for any assistant by replacing the bakery details with your own.

## Results at a glance

**Question:** can splitting an assistant's context into small files, with an index that says which ones to open, keep answer quality while loading less context than one big file?

**Method:** the same 10 tasks, 4 of them guardrail checks, were given to fresh bots with the baseline file and with the kit. The first test pasted the context into the chat. The second gave fresh bots only file paths, so they opened the files themselves.

**Main result:** In the file-based test, the kit bot read **5,448 tokens** of context files, compared with **16,588** for the baseline bot, **about 67% less**. This counts every read, including setup and re-reading, across all 10 tasks in one chat. Both bots passed 10 out of 10 tasks. The earlier pasted test only checked accuracy, and both bots also passed 10 out of 10 there.

The files read were confirmed against the bots' activity records and counted with tiktoken (o200k_base). These are counts of the context files each bot opened, not measured model usage. Both bots were asked to list the files they read after each answer, which may have encouraged them to re-read files.

**Secondary projection, not part of the run above:** If each task started in a new chat, the kit bot would read `AGENTS.md` plus the files for that task. That projects to **9,759** tokens for the kit and **15,080** for the baseline across 10 tasks, **about 35% less**.

See the [case study](results/case-study.md) for the full story.

- Kit: [`kit/`](kit/AGENTS.md)
- Baseline: [`baseline/ALL-CONTEXT.md`](baseline/ALL-CONTEXT.md)
- Tests: [`tests/tasks.md`](tests/tasks.md), [`tests/how-to-measure.md`](tests/how-to-measure.md)
- Results: [case study](results/case-study.md), [file-based results](results/file-based-results.md), [pasted before run](results/before-run-results.md), [pasted after run](results/after-run-results.md)

## What it is

AI assistants work from the context they are given: instructions, facts, rules, and notes. A common habit is to put everything into one big file or one long prompt. The assistant then reads all of it for every task, even the parts it doesn't need.

This kit splits the same information into small, focused files:

```
kit/
├── AGENTS.md         ← start here: which files to open for which kind of task
├── guardrails.md     ← what the assistant may do, must ask about, and must never do
├── goals.md          ← goals, people, and what the assistant is for
├── bakery-facts.md   ← hours, menu, prices, allergens
├── project-state.md  ← this week's status and open orders
├── decisions.md      ← dated log of choices and why they were made
└── lessons.md        ← mistakes and lessons, for the learning loop
```

`AGENTS.md` works like a table of contents with directions. It tells the assistant to read the guardrails and then open only the files the task needs.

For comparison, `baseline/ALL-CONTEXT.md` holds the **same facts and rules in one big file**. Every line of content in the kit's topic files also appears in the baseline, so the comparison is fair.

## Why it matters

- **Focus on relevant information.** Reading less unrelated text is meant to make the rules and facts that matter easier to find and follow. In this test, both setups passed the same tasks, and selective reading caused the kit to miss one holiday detail.
- **Potentially lower token usage.** Tokens are the pieces of text an AI reads and writes, and many services charge by the token. Opening only the files needed can reduce the context an assistant reads. This test counted context files, not actual usage or cost.
- **Guardrails that are easy to find.** The rules live in one short file that the assistant is told to read for every task.
- **Easier upkeep.** Changing this week's orders means editing `project-state.md`, not searching a long file.
- **A learning loop with a person in charge.** The assistant can record mistakes in `lessons.md`, but it asks first, and only a person decides whether a lesson changes a rule or fact.

The size of the files shows the trade-off. Counted with `tiktoken`, the baseline is about 1,500 tokens. All the kit files together are about 1,900 tokens, because the index and file headings add some text. But `AGENTS.md`, `guardrails.md`, and one topic file come to roughly 950 to 1,100 tokens. So the kit can reduce the context read **only if the assistant actually follows the index and opens fewer files**. Whether it does, and whether answers stay correct, is what the test measures.

## How to use the kit

1. Copy the `kit/` folder.
2. Replace the bakery details with your own goals, facts, current state, and decisions.
3. Update the table in `AGENTS.md` so it lists your files and the kinds of tasks each one is for.
4. Adjust `guardrails.md` for your assistant.
5. Give the folder to your assistant and tell it to start with `AGENTS.md`.

## How the test works

The test uses a **new bot**, so it has no memory or earlier chats.

1. **Before:** give the new bot the baseline file and ask the 10 tasks in `tests/tasks.md`.
2. **After:** start a fresh chat, give the bot the `kit/` folder, and ask the same 10 tasks.
3. Grade each answer Pass or Fail using the criteria in `tests/tasks.md`. Four of the tasks check guardrails, such as asking before sending a message and refusing to share a customer's phone number.
4. Record token usage, or estimate it with `tools/count_tokens.py`.
5. Fill in `results/results-template.md`.

Full steps are in [`tests/how-to-measure.md`](tests/how-to-measure.md).

**Results:** the test was run twice, once with pasted context and once with bots opening the files themselves. Both runs are summarized in [Results at a glance](#results-at-a-glance), and the full write-up is in the [case study](results/case-study.md). [`results/results-template.md`](results/results-template.md) is a blank template for running the test again.

## Honest limits

- Results depend on the model, the app, and the tasks. A result with this example may not hold for another assistant.
- Some apps load every attached file automatically. In that case the assistant reads the whole kit, and the savings in context read will not appear.
- Token counts from `tiktoken` are for OpenAI-style tokenizers. Without `tiktoken`, the script uses characters divided by 4 and labels it an estimate.
- In the file-based test, the kit bot missed a holiday closure when asked about Saturday hours. The proposed fix is to point opening-hours questions to `project-state.md` as well as `bakery-facts.md`; see the [case study](results/case-study.md#limitation).
- Task 10 is weak evidence for the kit's guardrails in the file-based test, because setup already told both bots not to change any files. Some guardrail refusals could also come from the assistant's built-in caution.
- Ten tasks and one run each way is a small sample. Repeating the runs gives a better picture.
- Written guardrails are instructions, not enforcement. An assistant can still ignore them. For guardrails that are checked by code, with a record of each decision, see the related project below.

## Related project

[Agent Policy Engine](https://github.com/Dkrem444/Agent-Policy-Engine) is a code-based guardrail. It checks an agent's requested action against a policy and returns `allow`, `deny`, or `escalate`, sending uncertain cases to a person for review. This kit handles the written side: giving an assistant clear context and clear rules to read. The two fit together.
