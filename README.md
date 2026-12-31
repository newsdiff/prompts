# newsdiff.io prompts

[![Tests](https://github.com/newsdiff/prompts/actions/workflows/tests.yml/badge.svg)](https://github.com/newsdiff/prompts/actions/workflows/tests.yml)

[newsdiff.io](https://newsdiff.io) compares how news outlets in different countries and languages report the same news, and identifies where their accounts really differ: on what happened, on who is responsible, or on how the reader should judge it. Language models read and compare the articles. This project contains the six prompts that instruct those models, in plain text that anyone can read, question, and test.

The prompts run on [cheapshot](https://github.com/newsdiff/cheapshot), a command-line program that sends the same request to any model. These pages call it the *runner*.

## Pipeline overview

newsdiff.io works on two levels:

- A *development* is one piece of news as several outlets report it within 48 hours.
- A *story* is the sequence of developments that belong to one event. A new story can have a single development.

<!-- diagram: start -->
```mermaid
flowchart TB
  N1["Group articles into developments"]:::private
  N2(["<b>event-questions</b><br/>List the questions the news raises"]):::model
  N3(["<b>outlet-account</b><br/>Record what each outlet tells its reader"]):::model
  N4(["<b>development-differentials</b><br/>Find where the outlets differ"]):::model
  N5(["<b>development-review</b><br/>Judge if each difference is real"]):::model
  N6["Group developments into stories"]:::private
  N7(["<b>story-differentials</b><br/>Write the story and its differences"]):::model
  N8["Check quotations and names"]:::private
  N9(["<b>story-review</b><br/>Correct what is wrong in the story"]):::model
  N10["Read by an editor, then published"]:::private

  N1 --> N2
  N2 --> N3
  N3 --> N4
  N4 --> N5
  N5 --> N6
  N6 -->|"only when the story has two or more"| N7
  N7 --> N8
  N6 -->|"otherwise"| N8
  N8 --> N9
  N9 --> N10

  classDef model fill:#dbe9ff,stroke:#3b6fb6,color:#1a1a1a
  classDef private stroke-dasharray: 5 5
```

Blue boxes are model prompts; dashed boxes are steps handled outside this project. The fixed rules that run between prompts are documented in each workflow's `README.md`.
<!-- diagram: end -->

The chart shows only the main steps that happen outside this project. newsdiff.io also collects the articles before the first prompt runs. Between the two levels, it stores and translates the results and applies any changes that an editor makes. Before `story-review`, it stores the draft story, applies the editor's changes to it, and compares the quotations and names in the draft with the articles. The results are part of the input to `story-review`. Published stories are also translated.

After each prompt, fixed rules validate and process the model's answer. The rules are program code in the folder [`rules/`](rules), one file for each workflow, and don't call a model. For details, see [Workflows](docs/workflows.md).

## The six prompts

Each prompt has its own folder, with a README and the instructions for the model, `prompt.md`.

| Prompt | Question for the model |
|---|---|
| [`event-questions`](prompts/development/1-outlet-account-ledger/event-questions) | Which questions does this news raise that outlets could answer differently, and what are the possible answers? |
| [`outlet-account`](prompts/development/1-outlet-account-ledger/outlet-account) | What does this one outlet tell its readers? |
| [`development-differentials`](prompts/development/2-development-differentials/development-differentials) | Where do the outlets leave their readers with different understandings? |
| [`development-review`](prompts/development/3-development-review/development-review) | Is each of these differences real? |
| [`story-differentials`](prompts/story/4-story-differentials/story-differentials) | What happened in this story, and which differences appear in several of its developments? |
| [`story-review`](prompts/story/5-story-review/story-review) | Is anything in this story wrong, and what is the smallest correction? |

### How to read a prompt

Start with the prompt's README, which explains what the prompt decides and when an answer is right. Then read `prompt.md`. For the other files in the folder, see [Prompt folder](docs/formats.md#a-prompt-folder).

The three prompts that write or correct text for readers also receive the newsdiff.io [house style](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/house-style/SKILL.md). It is maintained in a [separate repository](https://github.com/newsdiff/skills), included here as the Git submodule `newsdiff-writing/`.

## Test the prompts

[Set up the project](docs/running.md#set-up), and then run the free test, which checks the project's files, workflows, and test cases without calling a model:

```bash
cheapshot test
```

To test the prompts on real models, choose a line-up and [prepare it](docs/running.md#prepare-a-line-up). A *line-up* specifies which model serves each prompt. Each of the following commands runs every test case on one line-up, which takes about 120 calls, and prints whether each case passed:

```bash
cheapshot rank --use claude --store ~/answers    # uses the claude command
cheapshot rank --use agy --store ~/answers       # uses the agy command
cheapshot rank --use local --store ~/answers     # uses your own model server
```

To test a single case or prompt, or to compare line-ups, see [Test on a model](docs/running.md#test-on-a-model).

## Test cases

Each test case is a small event with its outlets, built around one mistake that is easy to make. In one case, an outlet states the cause of a flood in its own words, and a careless reading attributes the statement to the only person quoted in the article.

The test cases for a prompt are its *pack*. For the contents of a case, see [Test case](docs/formats.md#a-test-case). For how the faults in an answer become a score, see [How answers are scored](scoring/README.md).

All tests of the project are in the folder [`tests/`](tests):

| Folder | Contents |
|---|---|
| [`tests/prompts/`](tests/prompts) | The pack of each prompt |
| [`tests/open-points/`](tests/open-points) | Test cases that are waiting for a decision about a prompt's instructions |
| [`tests/runs/`](tests/runs) | Complete runs of one or more workflows, on stored answers |
| [`tests/rules/`](tests/rules) | [Tests of the fixed rules](docs/running.md#test-the-rules), written in Python |

## Project rules

1. Everything in an example or a test case is invented: every outlet, person, place, event, and article.
2. No prompt names a model. Models and their makers are named only in [`lineup.yaml`](lineup.yaml), and the programs that reach them only in the testing instructions.
3. A difference is never manufactured. It is reported only when it is real. An answer that finds no difference is complete, and no prompt, check, or test case asks for one.
4. A quotation always uses the article's own words, and a program locates those words in the article.
5. A prompt changes in one respect at a time, and the change is measured on the test cases before it is kept.

## Documentation

- [Test, run, and change the prompts](docs/running.md): setup, commands, and making changes
- [Workflows](docs/workflows.md): the steps around the prompts, and the terms
- [Prompt files and design decisions](docs/formats.md): the files of a prompt, and the reasons for their design
- [Ledger layout](docs/ledger-layout.md): how the statements of all outlets are set side by side
- [Answer schema rules](docs/answer-shape-rules.md): answers that every maker's models can produce
- [How answers are scored](scoring/README.md): faults, scores, and the referees

## License

This project is available under the [MIT license](LICENSE).
