# EP-002 Rotating equipment
Harness: `291-mec-module` · Priority: 1 · Status: in progress

## Goal
Select pumps, fans and compressors for their duty.

## Scope
- Duty points and curves.
- Driver power.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] Research of the discipline.
- [x] `rotating-duty` module, the power part of `pump-selection` for pumps and fans (CHG-001 keeps what is open).
- [ ] `compressor-selection` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
