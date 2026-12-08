# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tiars837/one-liner-ts-prompt-09-dec/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tiars837/one-liner-ts-prompt-09-dec/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in one shot. Entry for the make.fun bounty
[u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

## How it works

`main.py` (Python 3.13, standard library only, deterministic) writes the
formula text to `/output/entry.txt`. The formula sets the agent's role (staff
TypeScript engineer), spells out concrete constraints (strict mode, no `any`,
no casts, no `@ts-ignore`, typed errors), requires failing tests first, a
clean build + lint + test gate, hands-on end-to-end verification against the
acceptance criteria, and proof (exact commands and their output) before the
work can be called done. Placeholders `{APP}`, `{FEATURES}`, `{CRITERIA}`,
`{TEST_FRAMEWORK}` adapt it to any project.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```
