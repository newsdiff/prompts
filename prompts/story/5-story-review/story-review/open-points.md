# The story-review step: what is open

Each point has a default, and the instructions stand on it. A change of the [step](README.md) is named by its number under "Still to change" below.

| # | Open | What each way does | Default |
|---|---|---|---|
| 1 | **May the review correct the story's own differences?** It corrects those of a development; of the story's it corrects only the quotations | Allowed: a misstated difference of the story is put right. Not allowed: it is only recorded, under the class `other`. Allowing it needs change 2 first, because the story's differences have no names | Not allowed |
| 2 | **A correction of a quotation does not say which of its two texts it means,** the article's sentence or the English of it | A field of its own says it. Or the sentence is meant, and the English only when the words are not in the sentence: a word that stands in both then corrects the sentence | The sentence first |
| 3 | **Quotation marks in a correction.** The passage to be corrected is found whichever marks the model writes; the correction is taken as written | Taken as written: a straight mark can enter a text of curved ones. Made alike: a rule changes the model's words | Taken as written |
| 4 | **Does a correction in a development make the story's own verdict `edited`?** The text says it of a development taken out and of a hold, and not of a correction | `edited`: the story's verdict says that something in the story changed. `clean`: it says only what was found in the story's own texts | `clean`, by the rule that compares the verdicts with the findings; it sends back a right correction in `new/outlet-under-another-country` for this alone. Change 1, by which a rule computes the verdicts, ends the question |
| 5 | **Does the correction of a false "only" name the outlet that was left out?** "The correction removes the exclusivity and keeps who reported it" | The word goes and the sentence names those it named: it is true, and the reader does not learn who else reported it. Or the other outlet is named beside them, from the difference that records the claim | Either: the key of `new/alone-though-another-outlet-has-it` asks only that the claim of being alone goes and that those it named stay |

The pack is in [`tests/prompts/story-review/`](../../../../tests/prompts/story-review). One case waits in [`tests/open-points/story-review/`](../../../../tests/open-points/story-review): `new/undisputed-told-flat-and-attributed`, for change 7.

## Known issues

- It is not told what an empty story text means, nor what `removed_developments` is. Of the story's texts it is told that they were written from the developments, which is untrue of a story of one.
- It still records a story without a dispute as `thin`. On a story of one development, whose own texts are empty, such a record names a text that is not there; the workflow's rule lets it stand, because it corrects nothing.
- It supposes that the outlets of an earlier development can be read in its differences. Of a development out of scope the differences are not given, only its title, summary and days.
- One undisputed claim, stated by one side and attributed by the other, is not named as no difference.

## Still to change

Each is a change of its own, measured alone before it is kept, in this order.

1. The rule computes the verdicts from the findings; the answer keeps only the reason of a hold. Till then the verdicts are written before the findings they rest on.
2. The sides of a difference, and what the story cites of a development, get names.
3. The text says what a story of one development looks like.
4. A story without a difference is no longer recorded as `thin`.
5. The text says what `removed_developments` is, or the key goes.
6. The checklist goes, where a check or a rule above says the same.
7. An undisputed claim in neutral words is one claim, whether stated or attributed.
8. The reason is written before the class, the severity and the action it is the ground of, and the reason of a hold before the verdict.
9. What `exclusive_claim` and `entry_not_exclusive` ask to be compared with an earlier development is brought into line with what a development out of scope is given with.
10. A difference inside one development is not judged a second time. `development-review` has judged it on every statement it rests on; this step sees one quoted sentence a side at most. `entry_not_a_difference`, `entry_off_subject` and, inside one development, `entry_misstated` go, unless a measurement shows that they find real faults. `entry_not_exclusive`, and `entry_misstated` against another development, stay.
