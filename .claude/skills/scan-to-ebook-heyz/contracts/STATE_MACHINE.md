# Production State Machine v1.1

## Happy path

`INGESTED → NORMALIZED → READ → TRANSCRIBED → RECONSTRUCTED → QA_PASS → MERGED → MASTER_VERIFIED`

## Exception states

- `REVIEW` — human/source review required.
- `BLOCKED` — processing cannot continue.
- `MISSING` — source page is absent.
- `CONFLICT` — multiple source assets disagree.

## Guard rules

- A page cannot enter `QA_PASS` before `RECONSTRUCTED`.
- A page cannot enter `MERGED` before `QA_PASS`.
- `MASTER_VERIFIED` is only legal after `MERGED`.
- Any normal state may move to `REVIEW`, `BLOCKED`, or `CONFLICT` when evidence requires it.
- `MISSING` may only be resolved to `INGESTED` after a source asset is supplied.
- Rework from `REVIEW`/`CONFLICT` resumes at the explicit target state recorded by the operator; the CLI limits this to known states.

The executable transition table is in `scripts/state_machine.py`.
