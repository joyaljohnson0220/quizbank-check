# Quizbank Check

Check a JSON question bank for duplicate IDs, missing prompts and inconsistent answer keys before importing it into a quiz app. Runs locally using Python 3.8+ and its standard library.

## Try it

From this directory, run:

    python3 quizbank_check.py examples/demo.json

Expected output: `Passed: 3 questions`. To try a failing case, copy the example and change the first answer to Rectangle. The checker reports the question number and exits with status 1. Success returns 0, so the command also works as a build check.

## Write a bank

Use a UTF-8 JSON array. Give each question a distinct text `id`, a `prompt`, and a `type`.

| Type | Required answer fields |
| --- | --- |
| sba | Two or more distinct strings in `options` and one exact option in `answer` |
| vsa | One or more accepted strings in `answers` |
| ranking | Two or more distinct strings in `options` and a list in `answer` containing every option exactly once in the intended order |

See [the example bank](examples/demo.json) for each format. The checker validates structure and internal consistency. Authors remain responsible for the factual accuracy of prompts and answers.

## Development

Run `python3 -m unittest -v` from the repository root. For a bug report, include the smallest invented question that reproduces the issue, the command you ran, and the expected result.
