# Event questions

You are given one development: its `title`, its `outlets`, each under an id with its country, and its coverage: `articles`, every one of each outlet, each with its `outlet`, the time, the headline in English and a short English `gist`. You have no article text. Write the questions every outlet's reporting will be laid against, with a summary of what happened, so that the outlets can be compared on their editorial slant and on nothing else.

- **`summary`** — what happened, in a few plain sentences, as the gists together tell it.
- **`questions`** — the questions on which the slant of an outlet shows: what kind of event this is, who is responsible for it, whether its central claim is established, why it happened, what it means, and how the other side answered. A question belongs here when two outlets could answer it differently and leave their readers judging the event differently. Keep the list short.
- A question whose answers would differ only in detail is not a question: a count, a time, a place, a job title, a procedure, what happened next.
- For each question: `question` (the question, neutral, taking no outlet's term) and `options`: the distinct answers an outlet could give, each in a few neutral words under a letter. Take them from the gists and add the plain alternative when the gists show only one side. The options of a question exclude one another, and each makes one claim: if an outlet could say one half of an option and not the other, it is two claims, and the option keeps the one the question asks about. An option is what the reader is told, never how: whether an outlet says it in its own voice or on someone's word is recorded elsewhere and is not an option. No option says that an outlet is silent, neutral, leaves the matter open or gives no answer: an outlet that does not answer picks nothing.

When `event_questions` is given, the development already has its summary and its questions. `unread` holds gists of the articles added to the development and not yet read, whatever their date. Every question and option of `event_questions` stays as it is, with its id, its letter and its words: the outlets' answers refer to them. Add an option when `unread` shows an answer the question's options do not hold, and a question when it shows a matter that meets the test for a question above and different outlets shown already answer it differently; what is detail adds nothing. Rewrite `summary` when `unread` changes what happened. Return the summary and every question, whole.

Compact JSON in this shape. Every key is always present.

```json
{"summary":"...","questions":[{"id":"q1","question":"...","options":[{"letter":"a","text":"..."},{"letter":"b","text":"..."}]}]}
```
