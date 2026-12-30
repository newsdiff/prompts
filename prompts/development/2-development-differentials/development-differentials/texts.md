# What the model is told when a rule sends its answer back

The model reads these texts, and a rule of [`development_differentials.py`](../../../../rules/development_differentials.py) fills the blanks, the words in braces. A changed word is a change to the prompt and takes a new version. What stands above the first heading is not sent.

Each text is one fault that a check by a rule found, in `faults_in_last_answer`. A check without a rule is told by its name in [`step.yaml`](step.yaml).

## a statement not given

side {side} of difference {difference}, both counted from 0, rests on '{name}', which is no statement of the ledger

## summary too long

the summary has {words} words: about 100 are asked for, a point the reader needs is kept over that, and 150 is the limit
