# How answers are scored

This page explains how a model's answers to a prompt are scored, and which faults count. Answers are scored by their faults. [`faults.yaml`](faults.yaml) lists every kind of fault: what it is, how serious it is, which prompt it is charged to, and who finds it.

For the commands, see [Compare the line-ups](../docs/running.md#compare-the-line-ups). For the program that counts the faults, see [the runner's documentation](https://github.com/newsdiff/cheapshot/blob/main/docs/scoring.md).

## Score formula

Each prompt is scored separately for each line-up, on the same inputs:

> score = 100 − 100 × (10 × heavy + 3 × medium + 1 × light) ÷ answers owed

One answer is owed for each case in each [draw](../docs/running.md#test-on-a-model). You can change the three weights at the top of `faults.yaml`. A line-up without a fault scores 100, and the highest score wins. A score can fall below 0, so that two poor results can still be told apart.

In the following invented example, 18 cases in 3 draws make 54 answers owed:

| Line-up | Heavy | Medium | Light | Weighted | Score |
|---|---|---|---|---|---|
| A | 1 | 2 | 3 | 10 + 6 + 3 = 19 | 64.8 |
| B | 3 | 1 | 0 | 30 + 3 + 0 = 33 | 38.9 |

The results page also shows what the answers would cost at their makers' prices and how many tokens they used. For a model on your own server, it shows only the tokens.

## The referees

Most kinds of fault can be found only by reading the answer. Two models, the *referees*, do this independently of each other and with the same [prompt](referee/README.md). They come from different makers, and neither serves a line-up.

- If both referees name a fault, it counts.
- If only one referee names a fault, it is undecided. It counts for no one until a person rules on it in `rulings.yaml`, in the same folder as this page.
- If a test case failed, the fault that it failed for counts once, whether or not a referee names it.
- If the referees name different kinds for the same part of an answer, the lighter kind counts.

### The proof

Before any results page is written, the referees must prove that they judge correctly. Each referee reads the two handwritten answers of every test case. In the wrong answer, it must name the kind of fault that the case tests for. In the right answer, it must find no heavy or medium fault. For a kind marked `form: missed`, the referees read only the right answer.

## What counts once or not at all

- **One item of an answer,** such as one difference, counts once, at its most serious fault. Its other faults are listed without weight.
- **A correction by a review doesn't prove that the text was wrong.** If both referees find that the review changed something sound, the fault is charged to the review and no longer to the writer. If the review corrected a real fault wrongly, both the writer's fault and the review's fault count.
- **The number of differences in an answer** has no effect on its score, so that a line-up gains nothing by reporting more of them.
- **A story without a dispute, a development that is a round-up of comments, or an article on another matter** counts against no prompt, because no prompt in this project chose the articles.
- **A fault in the grouping of articles or developments,** or a fault whose origin can't be determined, is listed but charged to no one.
- **A fault that every line-up makes in most draws of a case** is listed under the prompt, because the prompt is at fault and not the models.
- **An answer that is missing through no fault of the model,** for example because of a failed sign-in, excludes the case for every line-up.
