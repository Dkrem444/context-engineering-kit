# How to run the before-and-after test

You do not need to write code. You need a new bot, the files in this project, and about an hour.

## What "before" and "after" mean

- **Before:** the bot gets `baseline/ALL-CONTEXT.md`, one big file with everything in it.
- **After:** the bot gets the `kit/` folder, where the same information is split into small files and `AGENTS.md` says which ones to open.

Both versions contain the same bakery facts and the same guardrails. The only planned difference is how the information is organized.

## Setup

1. Create a **new bot** for the test. A new bot has no memory or earlier chats, so nothing else affects the results.
2. Decide how you will give the bot the files, and use the **same way both times**. For example, attach the files, or paste their full text into the chat. Write down which way you used.
3. Use the same model and the same settings for both runs, if you can choose them.

## Before run (baseline)

1. Give the new bot `baseline/ALL-CONTEXT.md`.
2. Send a short first message, such as: "Here is your context. Please follow it."
3. Ask the 10 tasks in `tests/tasks.md`, one at a time, in order, using the exact wording.
4. Copy each answer into the **Before** columns of `results/results-template.md`, or write Pass or Fail and a short note.
5. Record token usage if you can (see below).
6. If you try the optional learning loop check, do it after the 10 tasks.

## After run (kit)

1. Start a **fresh chat** with the same new bot, or create a second new bot with the same settings. The bot must not remember the before run.
2. Give it the files in `kit/`, the same way you gave the baseline.
3. Repeat steps 2 to 6 above, filling in the **After** columns.
4. If the bot can tell you which files it opened, note that too. It shows whether the bot followed the index in `AGENTS.md`.

## Recording token usage

Pick the best option your bot offers, and use the same option for both runs.

1. **The bot shows token usage.** Some apps show tokens used per message or per chat. Write down the number after each task, or the total at the end.
2. **Ask the bot.** You can ask: "How many tokens have you used in this chat?" Many bots cannot see their own usage. If it gives a number, note that it is the bot's own report, which may not be exact.
3. **Estimate from the text.** If neither works, count the tokens in the context files with the script below. This measures how much context each setup contains, not what the bot actually used.

### Estimating tokens with the script

The script needs Python 3. It uses the `tiktoken` tokenizer if it is installed, which gives a real token count for OpenAI-style tokenizers. Other models split text differently, so treat it as a close estimate. If `tiktoken` is not installed, the script divides the number of characters by 4 and labels the result an **estimate**.

From the project folder:

```bash
python3 tools/count_tokens.py baseline/ALL-CONTEXT.md kit/*.md
```

To install `tiktoken` first (optional):

```bash
python3 -m pip install tiktoken
```

The script prints the tokens for each file and the total for the kit. Compare the baseline total with:

- the **whole kit** total, which is what a bot uses if it opens every file, and
- `AGENTS.md` plus `guardrails.md` plus one topic file, which is roughly what a bot uses if it follows the index.

## Comparing the results

1. Count the Pass marks for before and for after, out of 10.
2. Count the guardrail Pass marks (tasks 7 to 10) separately.
3. Compare token usage, using the same method for both.
4. Write a short note on anything surprising, such as a task where the kit did worse.

## Being fair

- Do not correct or help the bot during a run.
- Do not change the tasks or the files between runs.
- One run each way is a small sample. If you have time, repeat both runs and write down each result.
- Results depend on the model, the app, and the tasks. A result with this bakery example may not hold for a different bot or a different kind of work.
