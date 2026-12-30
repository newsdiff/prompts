# What the model is told when a rule sends its answer back

The model reads these texts, and a rule of [`story_review.py`](../../../../rules/story_review.py) fills the blanks, the words in braces. A changed word is a change to the prompt and takes a new version. What stands above the first heading is not sent.

Each text is one fault that a check by a rule found, in `faults_in_last_answer`. A check without a rule is told by its name in [`step.yaml`](step.yaml). The text `a finding that cannot stand` opens every fault of a single finding, with one of the texts under it as its {why}; `between two actions` joins the actions a class allows.

## a finding that cannot stand

finding {number} ({class}): {why}

## no such class

the prompt has no such class

## action not of its class

the action of this class is {allowed}, not {action}

## between two actions

or

## no such stage

made_by is no stage: '{made_by}'

## story without a text

the story holds one development and has no text of its own: the finding belongs on its development

## development not in scope

'{development}' is not a development in scope

## taken out is more than a development

only a development is taken out of the story: field membership, no difference, side or quotation

## before is not the title

before is not the development's title

## membership without delink

field membership goes with the action delink alone

## more than words in a text

a {field} is corrected in its words: no difference, side or quotation, and nothing removed

## a quote with a difference

a quotation is named alone, without a difference or a side

## no such quote

there is no quotation '{quote}'

## a difference of the story

of the story's differential only a quotation is corrected

## no such difference

there is no difference '{difference}'

## no such side

{difference} has no side {side}

## a side that cannot go

only a framing difference can lose a side: remove the whole difference

## a contradiction without a side

a contradiction is corrected in the claim of one side: name the side

## before not found once

before is found {times} times, not once: '{before}'

## nothing corrected

after is the same as before: nothing is corrected

## one removes what the other corrects

finding {first} and finding {second}: one removes what the other corrects or removes

## both correct the same words

finding {first} and finding {second} correct the same words

## corrects what goes

finding {number} corrects a difference that goes when its sides are removed

## verdict of a development

development {development} is {verdict}, its findings make it {made}

## verdict of the story

the story is {verdict}, its findings and developments make it {made}

## hold without a reason

the story is on hold and hold_reason does not say why

## reason without a hold

the story is not on hold and hold_reason says why it is
