# EP-004 Equipment lists and fabrication
Harness: `291-mec-module` · Priority: 2 · Status: open

## Goal
Keep the equipment list and the cut lists of fabricated parts.

## Scope
- Equipment list and data sheets.
- Cut lists.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `equipment-list` module.
- [ ] `cut-list` module.

## Source in EPC-291
fabrication/cutlist. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
