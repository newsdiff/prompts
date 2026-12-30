# Ledger layout

This page explains the layout of the ledger and the reasons for it. The ledger consists of two texts, answers and positions, which `development-differentials` uses to compare the outlets. No model writes it. Instead, the runner fills in [`ledger-layout.yaml`](../prompts/development/1-outlet-account-ledger/ledger-layout.yaml), so that anyone can read and question every word of the ledger. For the syntax of that file, see [the runner's documentation of layout files](https://github.com/newsdiff/cheapshot/blob/main/docs/project-files.md#a-layout-file).

## Example

The following excerpt is from the whole run `ledger-layout-rare-lines`:

```
q2 Had the terminal passed its last safety inspection?
  a it had passed
    2.q2a Vessmark Dispatch [Tomas Vale, director of Meridian Grain] «“We passed our last inspection without a single remark,” said Tomas Vale, director of Meridian Grain.»
  b it had failed or had been ordered to make repairs
    1.q2b The Callis Courier [unnamed] «According to a person the paper spoke to, the terminal failed its last inspection.»
    1.q2b The Callis Courier [the Arland port authority] «The Arland port authority said the terminal had been ordered in the autumn to repair its dust filters.»
  silent: 3 Harrow Quay Bulletin
```

## Layout decisions

| Decision | Reason |
|---|---|
| Each line contains one voice of a statement. It starts with the statement's name and ends with the outlet's sentence | If an outlet says something itself and also reports it from a source, the ledger shows both. A later step can cite the name that it reads on the line |
| An answer whose letter is not an option of its question has no line | A check on the answer of `outlet-account` sends it back |
| Every option of a question is printed, even if no outlet currently gives it | An earlier answer may name it |
| If the runner did not find a sentence, the line contains `(no sentence found)`, whatever English text the model wrote for it | A sentence that is not in the article is never shown as the outlet's |
| A statement counts as changed if anything on its lines has changed, including the English text of its sentence. Lines with the same name are compared together, in any order | One rule covers all three kinds of statement |
| The number of articles that carry a position is not shown | No rule of the comparison or the review reads it |

Before this step, the rules of the workflow determine which statements reach the ledger and ensure that no two are alike.

## Tests

The layout is tested by the [whole runs](running.md#run-the-free-test) of the outlet account ledger, which are in [`tests/runs/`](../tests/runs):

| Whole run | What it shows |
|---|---|
| `ledger-first-analysis` | An event that is compared for the first time |
| `ledger-layout-rare-lines` | An answer in other words, an earlier answer, a silent outlet, a source without a name, one answer in two voices and from two sources, a sentence that was not found although the model wrote its English text, and sentences in another language |
| `ledger-update` | An update in which statements are new, changed, and gone |
