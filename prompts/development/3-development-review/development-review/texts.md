# What the model is told when a rule sends its answer back

The model reads these texts, and a rule of [`development_review.py`](../../../../rules/development_review.py) fills the blanks, the words in braces. A changed word is a change to the prompt and takes a new version. What stands above the first heading is not sent.

Each text is one fault that a check by a rule found, in `faults_in_last_answer`. A check without a rule is told by its name in [`step.yaml`](step.yaml).

## rejected sides cannot go

of '{difference}' the rejected sides cannot go: only a framing difference can lose a side, each side named must be there, and two must be left
