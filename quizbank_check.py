"""Validate a JSON quiz bank using only the Python standard library."""

import argparse
import json
import sys
from pathlib import Path


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def unique_strings(value, minimum):
    return (
        isinstance(value, list)
        and len(value) >= minimum
        and all(has_text(item) for item in value)
        and len({item.strip().casefold() for item in value}) == len(value)
    )


def check_question(question):
    if not has_text(question.get("prompt")):
        yield "prompt must contain text"
    kind = question.get("type")
    if kind == "vsa":
        if not unique_strings(question.get("answers"), 1):
            yield "answers must contain one or more distinct accepted answers"
        return
    if kind not in ("sba", "ranking"):
        yield "type must be sba, vsa or ranking"
        return
    options = question.get("options")
    if not unique_strings(options, 2):
        yield "options must contain at least two distinct choices"
        return
    answer = question.get("answer")
    if kind == "sba" and answer not in options:
        yield "answer must match one of the choices exactly"
    if kind == "ranking":
        if not unique_strings(answer, 2) or set(answer) != set(options):
            yield "answer must rank every choice exactly once"


def validate(bank):
    if not isinstance(bank, list) or not bank:
        yield "bank must be a nonempty JSON array"
        return
    seen = {}
    for number, question in enumerate(bank, 1):
        if not isinstance(question, dict):
            yield f"question {number}: expected an object"
            continue
        identifier = question.get("id")
        if not has_text(identifier):
            yield f"question {number}: missing or blank id"
        else:
            key = identifier.strip()
            if key in seen:
                yield f"question {number}: id {key!r} repeats question {seen[key]}"
            else:
                seen[key] = number
        for error in check_question(question):
            yield f"question {number}: {error}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path, help="UTF-8 JSON question file")
    path = parser.parse_args().bank
    try:
        bank = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"{path}: {error}", file=sys.stderr)
        return 1
    errors = list(validate(bank))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Passed: {len(bank)} questions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
