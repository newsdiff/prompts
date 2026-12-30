# Workflows

This page describes the workflows that connect the prompts, and the data that passes through them. Read it to understand the pipeline in detail, or before you change a rule or a record.

A *workflow* is a short sequence of steps. Some steps are performed by a model, and the others by fixed rules. Each workflow has its own page, which describes the steps in order, explains every rule, and links to the tests of its rules:

1. [Outlet account ledger](../prompts/development/1-outlet-account-ledger/README.md)
2. [Development differentials](../prompts/development/2-development-differentials/README.md)
3. [Development review](../prompts/development/3-development-review/README.md)
4. [Story differentials](../prompts/story/4-story-differentials/README.md)
5. [Story review](../prompts/story/5-story-review/README.md)

The first three workflows process a development and are in the folder `prompts/development/`. The last two process a story and are in `prompts/story/`.

## Terms

For *development* and *story*, see the [pipeline overview](../README.md#pipeline-overview).

| Term | Meaning |
|---|---|
| *outlet* | A newspaper, news agency, broadcaster, or website whose articles are read |
| *statement* | One thing that an outlet tells its readers, in its own voice or in the words of someone it quotes. A statement is either an *answer* to one of the questions that the news raises, or a *position*, which tells the reader how to judge the news or whom to hold responsible |
| *account* | What one outlet has told its readers so far, statement by statement |
| *ledger* | The statements of all outlets, set side by side |
| *difference* or *differential* | A real difference between what the outlets tell their readers. Its *sides* are what each group of outlets says, with the statements that support it. A matter that only some outlets report has one side. A difference is *shown* if it is meant for readers; otherwise it is only kept on record |
| *turn* | An act or a decision that changed the course of a story |
| *pin* | The mark on one of the few differences that a reader of a story sees first |

## Files

The runner's documentation of [project files](https://github.com/newsdiff/cheapshot/blob/main/docs/project-files.md) describes the contents of every file in a workflow, how a workflow runs, and [how a rule is called](https://github.com/newsdiff/cheapshot/blob/main/docs/project-files.md#a-rule). The following files are specific to this project:

| File | Purpose |
|---|---|
| [`prompts/development/records.json`](../prompts/development/records.json) | Defines the records of the three development workflows. Each story workflow has its own `records.json` |
| [`ledger-layout.yaml`](../prompts/development/1-outlet-account-ledger/ledger-layout.yaml) | Defines the [ledger layout](ledger-layout.md), the only layout in the project |
| [`rules/`](../rules) | Contains the fixed rules, one file for each workflow, which `workflow.yaml` names under `rules` |
| `rules/house_style.py` | Applies the part of the house style that a program can settle, such as the format of a date |
| `rules/rule_tools.py` | Provides small helper functions for the rules |
| `rules/filled_texts.py` | Reads a prompt's `texts.md` for the rules that check its answers |

Apart from the [tests of the rules](running.md#test-the-rules), the files in `rules/` are the only program code in the project. A tool that measures or proves something belongs elsewhere.

## First analysis and update

A first analysis and an update run the same steps. Only the input differs. For a first analysis, pass these values:

| Record | Value |
|---|---|
| `event_questions` | `{"summary": "", "questions": []}` |
| `accounts`, `last_ledger`, `differences`, `quality_flags`, `decided_by_hand` | `[]` |
| `summary` | `""` |
| `next_difference` | `1` |

An update doesn't ask the questions again. It passes `event_questions` on unchanged.

## Ledger data

The layout step receives the lists `outlets`, `questions`, `answers`, and `positions`, and compares them with `last_ledger`. The first workflow returns the resulting `statements` in two records:

- `ledger` contains the fields that the later workflows need.
- `last_ledger` is for the next run. It contains the name of each statement, the list it belongs to, and the fields that the layout reads.

The last ledger is stored rather than recalculated from the accounts, because an account can be newer than the last comparison. If a run saves its readings and then fails, the statements from those readings must still count as new.

## Records

A *record* is a named piece of data that a workflow takes or returns.

### Where each record is defined

Each block of a schema is defined in one file, and the other files refer to it. A change in that file applies to every workflow at once.

| Data | Defined in |
|---|---|
| A difference, a quotation | `prompts/development/records.json` |
| The story's own texts and differences | `prompts/story/4-story-differentials/records.json` |
| The event's questions, and the sides that a review rejects | `output.json` of the prompt that writes them |
| Data that a workflow writes but doesn't return: `readings`, `comparison`, `review` | `output.json` of the prompt that writes it |

If a prompt receives only some fields of a block, its input schema names those fields and refers to the definition of each.

### Differences

**The third workflow completes a difference.** When a new or revised difference leaves the second workflow, it has no verdict, and the `outlets` and `articles` of its sides are empty. The same is true of a shown difference that has lost a side, or the outlets' own voice on a side, because a statement is gone.

**What the review holds back stays on record,** but readers and the story prompts don't receive it:

| Review result | What is kept | How an editor restores it |
|---|---|---|
| The difference is weak or wrong | The difference, with `"shown": false` and every side | Sets `shown` |
| The difference is sound, but one side is rejected | The side, which stays in `sides` and is named in `rejected_sides` | Removes its entry from `rejected_sides` |

### Input to the story workflows

**Both story workflows receive complete developments.** Each development has the shape defined in `prompts/development/records.json`, and includes the differences and sides that are not shown. The rule that prepares the prompt's input selects what the prompt needs. Each development also has its number and the following fields:

- For the story differentials: `state` and `pins`. A pin on a difference that is not shown stops the run.
- For the story review: `in_scope` and `article_count`. The review receives no other information about the articles.

**For the first version of a story,** pass `"new"` for every `state`, `[]` for every `pins` and for `removed_developments`, and a `published` record in which all texts and lists are empty.

**A later version preserves what readers already have.** `published` contains the story with an editor's corrections, and its `quotations`. If a side keeps its claim and its quotation, it keeps the published sentence, even if the other side is reworded. Anything that no development shows any longer must be left out: an answer that names such a sentence or article is sent back.

**The review receives the story with an editor's corrections applied.** If the story has only one development, workflow 4 doesn't write it, and the texts and lists of `story` are empty. In a long story, the `original` of every quotation can be empty. A correction then finds the sentence in the passage of the check finding that it answers.

### Side numbers and quotations

**In `check_findings` and `review_findings`, `side` counts all the sides of the stored difference.** The rules convert it to the number that the prompt receives, and back. The run stops if a check finding refers to something that the review can't answer: a development out of scope, a difference that is not shown, or a rejected side.

**For a sentence from an English article, `english` is empty** in every record. Only the input of `story-differentials` contains the sentence twice.

## Known gaps

Whole workflows are tested only on stored answers, because `cheapshot rank` measures one prompt at a time. The rules of the three development workflows don't cover the following situations yet:

| Situation | Current behavior |
|---|---|
| An answer lost its sentence because the article that it was quoted from was removed | A later reading that gives the same answer adds its article, but not its sentence |
| A difference has a large number of sides | The rules set no upper limit |
| The text of an article changed after it was read | No rule detects the change, and statements from the old text remain |
