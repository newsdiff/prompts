# Prompt files and design decisions

This page describes the files that make up a prompt and records the project's design decisions with their reasons. Read it before you change a prompt's settings, a check, a test case, or a line-up. The file formats belong to the runner and are described in the [runner's documentation](https://github.com/newsdiff/cheapshot/blob/main/docs/steps.md#run-a-step). The decisions are numbered so that other pages can refer to them.

## A prompt folder

| File | Contents |
|---|---|
| `README.md` | What the prompt decides, when an answer is right, and the version history |
| `prompt.md` | Every instruction, both for a first reading and for later articles, and the shape of the answer |
| `input.new.json`, `input.update.json`, `output.json` | Schemas for the input and the answer. `input.update.json` exists only if the prompt has a form for updates |
| `step.yaml` | The settings, and the checks that every answer goes through |
| `texts.md` | The messages that the model receives when a fixed rule finds a fault in its answer. Exists only if a rule checks the answer |
| `sealed.yaml` | A fingerprint of the text that the model receives, written by `cheapshot seal` |
| `open-points.md` | Questions that the instructions leave open, and planned changes |

All prompts also share [`shared/retry.md`](../shared/retry.md), the text that the model receives when its answer is sent back. `pipeline.yaml` names it once for every prompt.

The test cases are in the project's folder [`tests/`](../tests), at `tests/prompts/<prompt>/<form>/<case>/`. The form is `new` for a first reading and `update` for later articles. Cases that are waiting for a decision have the same layout in `tests/open-points/`.

## Model calls

1. **Each call sends two texts and returns one JSON answer.** The two texts are the instructions and the input. The model has no tools, writes no files, and sees no markup that is specific to one maker. Every service, local model, and command-line program supports this form.
2. **Both forms of a prompt can use the same file.** `outlet-account` has a single `prompt.md`, with a section that applies only when an earlier account is provided. An alternative with a separate text for each form was measured, together with a rewording of the whole prompt, and found fewer of the outlets' positions. If a form does have its own text, that text states only what the input contains from before and what the answer carries forward.
3. **Both forms return an answer of the same shape.** For example, only an update fills `repeated`, but a first reading also returns it, empty. This leaves a single schema to maintain.
4. **The model marks a quoted sentence by its first and last words.** The runner then finds the sentence in the article and saves it as `quote`. The words are in two named fields, `first_words` and `last_words`, because not every maker's strict mode can limit a list to exactly two items.
5. **The model doesn't return the outlet's number.** The runner knows which outlet it asked about, and a model can copy a number incorrectly.

## Settings (`step.yaml`)

6. **A prompt declares its tier, the kind of work it needs, and whether it reads raw articles.** You can then replace a model without changing a prompt.
7. **A person raises the version, and the runner seals it.** A result belongs to one exact text, and the seal reveals any change to that text. For what a seal covers and what it refuses, see [Seal a version](https://github.com/newsdiff/cheapshot/blob/main/docs/steps.md#seal-a-version).
8. **The prompt's `README.md` lists each version with its result on the pack.** The figures for the current version are for the pack as it is now. The figures for an earlier version are for the pack as it was then. For example, `9 of 11 (8–10 over the draws)` means that 9 of the 11 cases pass in more than half of the draws, that the worst draw passes 8 cases, and that the best draw passes 10.
9. **Checks are part of the settings, and test cases use the same vocabulary.** Anyone can read a check in the settings, which would not be possible if it were hidden in a program. A check must hold for every answer from every model.
10. **A check sends an answer back only if the fault would do harm.** All other faults are only recorded, and a recorded fault doesn't fail a test case. A fault does harm if it would do any of the following:
    - Stop a later rule.
    - Leave something that can't be stored.
    - Lose an answer, a side, or an outlet without a trace.
    - Hide an answer that was given before.
11. **The model is told exactly what was wrong.** The retry input contains the fault in the field `faults_in_last_answer`:

    | Fault | Message to the model |
    |---|---|
    | A check failed | The name of the check |
    | A check by a rule failed | The rule's sentences, from `texts.md` |
    | The answer could not be read | `the answer was not readable JSON`; `last_answer` then contains the raw text |
    | The shape was wrong | `the answer did not have the agreed shape: <path>: <what is wrong>` |
    | A length limit cut the answer | `the answer was cut short before its end` |
    | The model refused | `no answer was given` |

    No input can use the field names `faults_in_last_answer` and `last_answer`. The runner validates the input against its schema before it adds them.

## Check vocabulary

12. **Checks and test cases use only the [tests that the runner provides](https://github.com/newsdiff/cheapshot/blob/main/docs/steps.md#checks).** A check that needs more, for example one that has to look something up, is written as a [rule](https://github.com/newsdiff/cheapshot/blob/main/docs/steps.md#a-check-by-a-rule), and its [tests](running.md#test-the-rules) are stored with those of the other rules. The runner's documentation doesn't mention the following details:
    - An `each` check passes when it finds nothing. If a check must find something, pair its `each` with a `count`. With `per` and `where`, a group in which no item passes counts as 0.
    - `contains` also matches part of a word. To prevent a match inside a longer word, include the adjacent space in the text.
    - If a path into the answer names a key that the answer's shape doesn't have, the run stops.
    - In a filter, `[key=value]` is refused on a field that contains a list, and `empty` is refused on a flag or a number.
    - `find_quote` with an empty `last_words` marks only the first words. With an empty `first_words`, it fails. It ignores the type of apostrophe, the difference between ё and е, and markup between `<` and `>`. It doesn't test whether the passage is a single sentence.
    - `find_quote` uses the first occurrence of the opening words, and then the first occurrence of the closing words after it. If the closing words overlap the opening words, the passage never ends before the opening words do.
    - A passage saved with `write_into` omits the quotation marks and the full stop around it.
    - `stands_in` fails on an empty text.

## A test case

13. **Each case names the fault that it tests for.** `fault` describes the fault in one sentence, and `kind` gives its kind from [`scoring/faults.yaml`](../scoring/faults.yaml). A failed case then has the same weight as that fault.
14. **The key refers only to what the input contains.** The *key* is the set of checks that a right answer must pass. It can refer to the questions, the article labels, and the words in the input. It never uses a name that an earlier prompt created, because the key would then fail as soon as that prompt changed.
15. **Two handwritten answers are stored beside the input.** `right-answer.json` must pass the key, and `wrong-answer.json` must fail it.
16. **Invented countries use codes that are reserved for private use,** such as `XA` and `XB`. A public project about slant in the news must not make a false claim about a real country.
17. **Each case is in one language, and each pack covers English, Russian, and Ukrainian.**
18. **An update case is self-contained.** Its input contains the results of earlier steps exactly as those steps write them. A ledger, for example, appears as its layout prints it. An editor's work, such as a corrected wording or a difference that was held back, is included in the same way.

## The line-up (`lineup.yaml`)

19. **A profile gives the exact name of a model, never an alias.** The model behind an alias can change without a trace.
20. **The restriction on raw articles is data in the line-up.** The runner applies it before it sends a request, so the runner itself doesn't need to know anything about news.

## Generated pages

21. **A page is written either by a program or by a person, never by both,** because the program replaces the whole page. The only exception is the chart on the front page, which the runner writes between two marker lines.
