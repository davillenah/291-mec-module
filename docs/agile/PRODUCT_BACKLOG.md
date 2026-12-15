# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: mechanical engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every mechanical study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Rotating equipment | Select pumps, fans and compressors for their duty. | `docs/specs/epics/EP-002-rotating-equipment.md` | 1 | in progress |
| EP-003 | Static equipment | Check pressure vessels and tanks. | `docs/specs/epics/EP-003-static-equipment.md` | 2 | open |
| EP-004 | Equipment lists and fabrication | Keep the equipment list and the cut lists of fabricated parts. | `docs/specs/epics/EP-004-equipment-lists-and-fabrication.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `rotating-duty` (MEC-MC-01): hydraulic power (rho g Q H for pumps, Q dp for fans), shaft power with the declared efficiency, motor from the declared ratings with the declared margin. Still open: the base standards the owner chose (ASME VIII Div. 1, API 650, ISO 12944, ASHRAE and SMACNA) are not in the library; choice of the model on its curve, NPSH, system curve, compressors. | First calculation of the discipline. | `src/mechanicalharness/modules/rotating_duty/` | 1 | in progress |
