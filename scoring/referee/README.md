# referee

**What it decides.** Which of its instructions an answer broke, if any. For each fault, the referee returns the part of the answer that contains it, the kind of fault, the instruction in its own words, whom or what the fault concerns, and the reason.

**Where it runs.** Outside every workflow. It reads the answers of the six prompts. For which models act as referees and when a fault counts, see [How answers are scored](../README.md#the-referees).

**Tier.** Judgement, which describes the kind of work. The tier doesn't determine the model: `referees` in [`lineup.yaml`](../../lineup.yaml) names the two models. The referee can receive article text, because one of the six prompts does.

The prompt has one form. For the files in this folder, see [Prompt folder](../../docs/formats.md#a-prompt-folder). The referee has no test cases of its own, because it is tested on those of the six prompts.

## Input

| Key | Contents |
|---|---|
| `instructions` | The complete text that the judged prompt gave its model |
| `kinds` | The kinds in [`faults.yaml`](../faults.yaml) that a referee can find in an answer to that prompt. The prompt text itself lists none |
| `input` | The input that the judged answer was made from |
| `items` | The judged answer in parts, such as `differences[2]` or `summary`. An empty list produces no part |

The referee is not told which model, line-up, case, or draw the answer comes from, or what the other referee found.

## When an answer is right

- If the judged answer broke no instruction, the referee returns an empty list. This is a complete result.
- Every fault is based on a written instruction, quoted by its first and last words, and is demonstrated by words that were there to read. The referee's personal taste is not a ground for a fault.
- An answer that faithfully follows a wrong input has no fault. A review is judged on what it passes, changes, and removes.
- The referee never asks for a difference. It is not a fault if an answer reports few differences or none, and the referee doesn't name differences that the answer could have reported.
- If there is doubt, there is no fault.
- If something was left out and no part of the answer is the place for it, `item` is empty, and `about` names what was left out or who it belongs to.

For what is undecided or not measured, see [Open points](open-points.md).

## How it is proved

[The proof](../README.md#the-proof) uses the right and the wrong answer of every test case.

## Versions

| Version | What changed | Proof |
|---|---|---|
| 1 | The first text | Not proved yet |
| 2 | The words of the text are those of the fields and pages | Not proved yet |
