# Test, run, and change the prompts

This page explains how to set up the project, test the prompts on a model, run them on an input, and change them. Run every command from the project's root folder.

## Set up

1. Clone the repository together with its submodule `newsdiff-writing/`:

   ```bash
   git clone --recurse-submodules https://github.com/newsdiff/prompts.git
   cd prompts
   ```

   If you cloned the repository without that option, run `git submodule update --init`.

2. [Install the runner](https://github.com/newsdiff/cheapshot#install), cheapshot. You need a version that supports projects. To check yours, run `cheapshot test --help`, which works only on a version that does.

3. Install Python 3.11 or later, and make sure that it is on your path as `python3`. The fixed rules need it. They don't need any packages, but [their tests](#test-the-rules) do.

You can now run the [free test](#run-the-free-test). To call a model, prepare a line-up first.

## Prepare a line-up

Prepare only the line-ups that you want to test:

| Line-up | Install | Sign in |
|---|---|---|
| `claude` | Claude Code, the command-line program `claude` | Start `claude` once and sign in to your account |
| `agy` | Antigravity's command-line program `agy`, on macOS or on Linux with kernel 6.2 or later | Run `agy login` |
| `local` | Your own model server, which must respond at `/v1/chat/completions` | Not required. Configure the server's address as described below |

API keys in your environment have no effect on `claude` and `agy`, because the runner doesn't pass them on.

To use `local`, add the server's address to the runner's config file, `~/.cheapshot/config.yaml`. Use the name that `connection` has in `lineup.yaml`:

```yaml
providers:
  own-host:
    base_url: http://localhost:8000    # the server's address, without /v1
    max_tokens: 6000                   # stops an answer that would not end by itself
    # api_key_env: MY_KEY              # for a hosted service: the variable that holds the key, never the key itself
```

The profile that `local` uses in `lineup.yaml` must match your server: `model` is the name under which the server offers its model, and `settings` contains fields that are sent with every request. To use a different model, [add a profile](#add-a-model).

In the same config file, you can also set `concurrency`, the number of calls that run at once, and `timeout`, the time limit for one call. For a server, set them under its connection. For a command, set them under `claude-command` or `agy-command`.

## Test

### Run the free test

`cheapshot test` calls no model and costs nothing. It checks the project's files and runs the following:

- Every *whole run* in `tests/runs/`, which takes an input through one or more workflows, on the answers stored with it.
- Every test case in `tests/prompts/`, on the two handwritten answers stored beside it.

To test a single workflow, add its folder, as in `cheapshot test prompts/story/5-story-review`. The command doesn't accept the folder of a group, `prompts/development/` or `prompts/story/`.

A line that begins with `NOTICE` is not a failure. It tells you that something is out of date, and what it is.

### Test the rules

The fixed rules are Python functions. Their tests are in `tests/rules/`, with one file for each workflow and one for the house style. They call no model and take less than a second. The name and description of each test say what the rule does in that case. GitHub runs the same tests on every push to `main` and every pull request.

1. Install [pytest](https://docs.pytest.org) once, in an environment of its own:

   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r tests/requirements.txt
   ```

2. Run the tests after every change to a rule:

   ```bash
   .venv/bin/pytest tests
   ```

   If a test fails, pytest shows what the rule returned beside what was expected. To see long records in full, add `-vv`.

3. Run `cheapshot test`, which checks that the rules work together with the other steps of the workflows.

### Test on a model

`cheapshot rank` runs test cases on the models of a line-up. For each answer, it prints a line with the prompt, the case, the model, and whether the case passed. If the case failed, the line also contains the reason and the answer.

The following examples use the `claude` line-up. To test another one, replace `claude` with `agy` or `local`. If you omit `--use`, the command runs all line-ups, so all of them must be prepared.

Run one test case of one prompt:

```bash
cheapshot rank prompts/development/1-outlet-account-ledger/outlet-account --case own-voice-flat --use claude --store ~/answers
```

Run all test cases of one prompt:

```bash
cheapshot rank prompts/development/1-outlet-account-ledger/outlet-account --use claude --store ~/answers
```

Run all test cases of all six prompts:

```bash
cheapshot rank --use claude --store ~/answers
```

You can also pass the folder of a workflow or of a group, such as `prompts/development`.

A model can answer the same case differently each time. To run each case three times, add `--draws 3`. Each repetition is called a *draw*.

The `--store` option names the folder where every answer is saved. The runner doesn't request an answer that is already there, so you can restart an interrupted run at no extra cost. Store answers on real articles in a folder outside every repository.

### Compare the line-ups

To compare line-ups, run each one with its calls recorded in a file, and then score the files together. You need at least two line-ups.

1. Run each line-up that you want to compare:

   ```bash
   mkdir -p ~/calls
   cheapshot rank --use claude --store ~/answers --draws 3 --calls ~/calls/claude.jsonl
   cheapshot rank --use agy --store ~/answers --draws 3 --calls ~/calls/agy.jsonl
   cheapshot rank --use local --store ~/answers --draws 3 --calls ~/calls/local.jsonl
   ```

2. Score the results:

   ```bash
   cheapshot score ~/calls/claude.jsonl ~/calls/agy.jsonl ~/calls/local.jsonl --store ~/answers
   ```

   The command prints a [score](../scoring/README.md) for each line-up on each prompt, based on the faults that the checks and the test cases found. It doesn't name a winner until the two [referees](../scoring/README.md#the-referees) have read the answers.

3. Prove the referees, which run on the `claude` and `agy` commands:

   ```bash
   cheapshot score --prove --store ~/answers          # shows what is stored and how many readings are missing
   cheapshot score --prove --store ~/answers --ask    # calls the referees for the missing readings
   ```

4. Repeat the command from step 2 with `--ask`, so that the referees read the answers. To write the results to `scoring/results.md`, also add `--write`.

Don't add `--write` to `cheapshot rank`, which would write pages of a different kind.

## Run on an input

To run the three development workflows in sequence, use `--chain`. This example uses the invented event of a whole run. The command-line program `jq` takes the input out of the run's file:

```bash
jq .given tests/runs/development-first-analysis.json > ~/given.json
cheapshot call --chain development --data invented --store ~/answers \
  -i ~/given.json -o ~/handed-back.json
```

To run a single workflow, use `--workflow`. Run the two story workflows this way, because work outside this project happens between them:

```bash
jq .given tests/runs/story-review-one-fault-to-correct.json > ~/given.json
cheapshot call --workflow prompts/story/5-story-review --data invented --store ~/answers \
  -i ~/given.json -o ~/handed-back.json
```

To run a single prompt on one input, use `--step`. This example uses the input of a test case, which `jq` puts on one line:

```bash
jq -c '{id: "try", input: .}' tests/prompts/outlet-account/new/own-voice-flat/input.json \
  | cheapshot call --step prompts/development/1-outlet-account-ledger/outlet-account --form new --data invented --store ~/answers
```

The following options apply to all three commands:

- `--use` selects the line-up. Without it, the runner uses the default in `lineup.yaml`.
- `--draw 2` requests a second answer to the same input.
- `--data invented` marks the input as invented. For real articles, omit it, so that the rules for real data apply.

## Add a model

1. Add a profile to `lineup.yaml`, as described in the [runner's documentation](https://github.com/newsdiff/cheapshot/blob/main/docs/line-ups.md#the-line-up-file).
2. For a server or a service, add its connection to the config file, as described in [Prepare a line-up](#prepare-a-line-up).
3. Measure the model. Replace `PROFILE` with the name of the profile:

   ```bash
   cheapshot rank --profile PROFILE --store ~/answers --draws 3
   ```

4. To use the model, name its profile in a line-up, either for a tier or, by the prompt's name, for a single prompt.

## Change a prompt

Before you start, read the prompt's `README.md`, `prompt.md`, and `open-points.md`, and the [rules for writing a prompt](https://github.com/newsdiff/skills/blob/newsdiff-writing--v1.0.0/skills/prompt-writing/SKILL.md).

Measure the change in three stages, so that you can drop a wording that fails before the most expensive runs. In the following commands, `NAME` is the default line-up in `lineup.yaml`.

1. Try the wording once on each case that it affects. At this stage it is a draft and doesn't need a version:

   ```bash
   P=prompts/development/3-development-review/development-review
   # edit $P/prompt.md
   cheapshot rank $P --case CASE --use NAME --store ~/answers --draws 1
   ```

2. Run all the prompt's cases with three draws. A prompt can have two *forms*, one for a first reading and one for an update. A gain on one form with a loss on the other counts as a loss:

   ```bash
   cheapshot rank $P --use NAME --store ~/answers --draws 3
   ```

3. When you have a wording to keep, raise its version and seal it. Measure every line-up before a release:

   ```bash
   # raise `version` in $P/step.yaml
   cheapshot seal $P
   cheapshot rank $P --store ~/answers --draws 3
   # add a line to the versions in $P/README.md: what changed, and the result
   cheapshot test
   ```

If the instructions leave the right answer to a test case open, move the case to `tests/open-points/` and describe the point in the prompt's `open-points.md`. `cheapshot test` doesn't read the cases there. To run them on a model, add `--pack tests/open-points/PROMPT` to `cheapshot rank $P`, where `PROMPT` is the prompt's name.

### What needs a new version

| If you change | Raise the version of |
|---|---|
| `prompt.md`, `output.json`, the name of a check that sends an answer back, or a file listed under `sealed_with` in `step.yaml` | That prompt |
| [`shared/retry.md`](../shared/retry.md) | All six prompts and the referee prompt |
| The house style, when `newsdiff-writing/` moves to a commit that changes it | `development-differentials`, `story-differentials`, and `story-review` |
| The [ledger layout](ledger-layout.md) | `development-differentials`. Also rewrite its test cases that contain a ledger |
| Any other part of a check, a rule, or a test case | None. Run `cheapshot rank` again and replace the figures for the current version |

Some changes have further consequences:

- If you change a prompt, a test case, or a kind of fault, [the proof of the referees](../scoring/README.md#the-proof) must be repeated.
- The fault classes of `story-review`, and the actions that each class allows, are defined both in its `prompt.md` and in the [rules of its workflow](../rules/story_review.py). Change both together.

## Change a rule or a workflow

The rules of each workflow are in one file in the folder [`rules/`](../rules). When you change a rule, update its [tests](#test-the-rules) and the whole runs that it affects in the same commit.

A rule must not contain any sentence that a model reads. If a rule checks an answer, the messages for the model are in `texts.md` beside the prompt, and the rule fills in the blanks. If you add a `texts.md`, list it under `sealed_with` in `step.yaml`, because the runner can't detect which files a rule opens.

The runner generates the workflow pages and the chart on the front page from `pipeline.yaml`, the workflow files, and the rules. Write the text in these files for a non-technical reader, and regenerate the pages in the same commit:

```bash
cheapshot test --write
```

After any change, `cheapshot test` must finish without a failure and without a `NOTICE` that you can't explain.
