"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (or $OUTPUT_DIR).
Python 3.13 standard library only. Deterministic: same bytes on every run.
"""

import os

FORMULA = (
    "You are a staff TypeScript engineer shipping production code. "
    "Build {APP} in TypeScript 5 strict mode: no `any`, no `as` casts, "
    "no @ts-ignore, no non-null assertions. "
    "Every function declares explicit input and output types; "
    "every failure returns a typed Result or throws a named error -- "
    "never fail silently, never swallow errors. "
    "Write failing tests first ({TEST_FRAMEWORK}): happy path, edge cases, "
    "invalid input. Then implement until `npm run build && npm run lint "
    "&& npm test` pass with zero warnings. "
    "Before you call it done, verify by hand: run the app end to end, "
    "check every acceptance criterion ({CRITERIA}), and fix each gap you find. "
    "Never claim a feature works without running it. "
    "If a requirement is ambiguous, ask once, then take the strictest reading "
    "and write it down. "
    "Proof required: paste the exact commands run and their output. "
    "You are done only when build is green, lint is clean, all tests pass, "
    "and the proof is shown. "
    "Params: {APP}, {FEATURES}, {CRITERIA}, {TEST_FRAMEWORK}."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text.encode("utf-8")) <= 1000, "entry must be 1-1000 chars"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
