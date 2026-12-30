# Answer schema rules

This page lists the rules for `output.json`, the file in a prompt's folder that describes the shape of the answer. Read it before you write or change one.

The file contains a single JSON Schema. Every maker's service must accept and enforce it in strict mode, and so must the local servers that can enforce a schema and the makers' command-line programs. The rules describe what all of these support.

## Rules

1. The top level is a plain object, never a list or a choice between shapes. Each maker accepts a different form of choice.
2. Every object lists its `properties`, sets `additionalProperties: false`, and names every property in `required`. Some makers demand this, and none refuses it.
3. No value is null. An unused string is `""`, an unused list is `[]`, and an unused flag is `false`. Every maker accepts nullable values, but each writes them differently, and some models allow at most 16 nullable or either-or values in a whole schema.
4. The schema uses only these keywords: `type`, `properties`, `required`, `additionalProperties`, `items`, `enum`, and `description`.
5. The schema uses no other keyword, because at least one maker refuses it or silently ignores it. Examples are `oneOf`, `allOf`, `anyOf`, `not`, `if`, `const`, `default`, `pattern`, `patternProperties`, `minLength`, `maxLength`, `minimum`, `maximum`, `minItems`, `maxItems`, `$ref`, `$defs`, `$schema`, `nullable`, and any keyword that is specific to one maker. Some makers return an error for an unknown keyword, and a local server may skip it without a warning. To limit a length or a count, state the limit in the prompt and enforce it with a check.
6. No object has keys that the model invents. Use a list of objects with fixed keys instead.
7. The schema is not recursive, and it is at most ten levels deep.
8. The values of an `enum` are plain strings that never differ only in capitalization.
9. The order of `properties` is the order in which the model writes them. A field that contains the grounds for a result comes before the result. Never name such a field `reasoning`, `thinking`, or `trace`, because one maker lists these names as a cause of refusal.
10. In a list of objects, the last key of each item is short. A long last field can cause the list to end after its first item.
11. The prompt also shows the shape, once, with the keys in the same order. Some local servers enforce a schema without showing it to the model.
12. The runner validates every answer against the schema itself, whatever the service promised. It reads values by key, never by position, because command-line programs and tool calls don't guarantee an order.

## When an answer is complete

The runner accepts an answer only if the service or the program reports that the model finished by itself. Any other answer was cut off or refused.

| Field in the reply | The answer is complete only if |
|---|---|
| `stop_reason` | The value is `end_turn` |
| `finish_reason` | The value is `stop`, and there is no refusal |
| `finishReason` | The value is `STOP` |
| The envelope of a command-line program | It reports success and no error, and the structured answer is present |

The model's thinking must arrive separately from the answer, and is discarded. If a local server leaves the thinking in the text, change the server's configuration.

## What is not verified

- The rules are based on the makers' documentation. Only a run with `cheapshot rank` proves that a schema works on a model, and a pass on a local server proves nothing about the others.
- No source was found that forbids an empty list, but not every maker explicitly allows one.
