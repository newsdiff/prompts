# What the model is told when a rule sends its answer back

The model reads these texts, and a rule of [`story_differentials.py`](../../../../rules/story_differentials.py) fills the blanks, the words in braces. A changed word is a change to the prompt and takes a new version. What stands above the first heading is not sent.

Each text is one fault that a check by a rule found, in `faults_in_last_answer`. A check without a rule is told by its name in [`step.yaml`](step.yaml).

## no such sentence

development {development} shows no sentence of '{statement}', which a side quotes: {claim}

## from an article its side does not name

the sentence of '{statement}' in development {development} is from article '{article}', which its side does not name: {claim}
