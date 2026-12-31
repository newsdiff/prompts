# development-review

**What it decides.** Whether each difference written about one development is real and correctly formed: `sound`, `weak` or `wrong`, each with a reason.

**Where it stands.** The one prompt of the workflow [3. Development review](../workflow.yaml), which follows the development differentials. One call for a development, on every difference that is shown to readers and that no review has read yet. It writes no difference and rewords none. With nothing to judge the call is not made.

**Tier.** Judgement. It reads no article: it is given the differences and, for each side, the statements it rests on, each with its outlet, whose words they are and the sentence.

The files of this folder are explained in [Prompt folder](../../../../docs/formats.md#a-prompt-folder).

There is one form: an update changes which differences are sent, never what is asked of them.

## What follows from a verdict

A `sound` difference stays shown. A `weak` or `wrong` one is held back from readers and kept on record with its class and reason. A side of a sound difference named in `rejected_sides` stays on record and is not shown; the difference stays shown with its other sides.

## When an answer is right

What a real difference is stands in this prompt and in [`development-differentials`](../../2-development-differentials/development-differentials/README.md), each in its own words, because each model is given one prompt alone. A change to what counts as a difference is made in both, there first.

- A real difference is never struck because it is subtle, because one outlet alone holds a side, or because the outlets that disagree are of one country.
- A dispute between the people in the news is not a difference between the outlets that report it to every reader alike.
- One claim in two wordings or two voices, two counts of two things and two topics are not differences.
- Each difference is judged by itself, and each gets a verdict. No number of sound or wrong verdicts is wanted.
- The reason names what in the sides shows the verdict.

Known issues, and what is still to change: [open-points.md](open-points.md).

## Versions

| Version | What changed | Packs |
|---|---|---|
| 1 | The instructions already in use, moved: the names of the fields changed, and what the shape of the answer forces | 25 of 25 (24–25 over the draws) |
| 2 | The mark `unsure` is gone; a doubt still goes to the milder verdict | 25 of 25 (25–25 over the draws) |
| 3 | Each side comes with its statements and their sentences, in place of the outlets that hold it | Default line-up: 24 of 24 (24–24 over the draws). Over ten draws `one-outlets-reading-of-the-event`, now a [waiting case](../../../../tests/open-points/development-review/new/one-outlets-reading-of-the-event), passed 8 (10 before) and `fact-against-suspicion-as-contradiction` 10 (10 before). Of the 89 first answers, 4 were sent back, all on the latter case (none before). Second line-up of `lineup.yaml`: 24 of 24 (24–24). Local line-up: 18 of 24 (16–19) |
| 4 | The words of the text are those of the fields and pages | Default line-up: 24 of 24 (24–24 over the draws). The two other line-ups are not measured on this version |
| 5 | Two sides that hold one position, parted by voice or by a word of doubt, are the same slant. A denial, a reason to doubt, or the statement that a thing is not established still opposes it | Default line-up: 32 of 32 (32–32 over the draws). The two other line-ups are not measured on this version |
| 6 | Two kinds of difference are judged | Default line-up: 30 of 30 (30–30 over the draws). The two other line-ups are not measured on this version |
