"""Plugin facade of the duty of pumps and fans."""
from pathlib import Path

from mechanicalharness.contracts.envelope import Output
from mechanicalharness.core import language
from mechanicalharness.core.formatting import compact
from mechanicalharness.core.module import Module
from mechanicalharness.core.storage import read_json
from mechanicalharness.modules.rotating_duty import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=2):
    return compact(round(value, digits))


class RotatingDutyModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        return tuple((m, domain.duty(m, p.ratings_kw, p.motor_margin)) for m in p.machines)

    def outputs(self, p, r):
        rows = [dict(tag=m.tag, kind=m.kind, flow_m3_h=m.flow_m3_h, hydraulic_kw=round(d.hydraulic_kw, 3), shaft_kw=round(d.shaft_kw, 3),
                     required_kw=round(d.required_kw, 3), motor_kw=d.motor_kw) for m, d in r]
        return [Output("mechanical.rotating_duty", rows, "-")]

    def markers(self, p, r):
        w = words()
        table = [w["header"], "|---|---|---|---|---|---|---|---|---|"]
        for m, d in r:
            point = f"{_n(m.head_m, 1)} m" if m.kind == "pump" else f"{_n(m.pressure_pa, 0)} Pa"
            motor = f"{_n(d.motor_kw)}" if d.motor_kw is not None else w["no_rating"]
            table.append(f"| {m.tag} | {w['kinds'][m.kind]} · {m.service} | {_n(m.flow_m3_h, 1)} | {point} | {_n(m.efficiency * 100, 1)} | "
                         f"{_n(d.hydraulic_kw)} | {_n(d.shaft_kw)} | {_n(d.required_kw)} | {motor} |")
        missing = [m.tag for m, d in r if d.motor_kw is None]
        matters = [w["matters"]["no_rating"].format(tags=", ".join(missing), largest=_n(p.ratings_kw[-1]))] if missing else []
        sources = "; ".join(sorted({f"{m.tag}: {m.efficiency_source}" for m, d in r}))
        return {"MACHINES": str(len(r)), "MARGIN": _n(p.motor_margin), "MARGIN_SOURCE": p.margin_source,
                "RATINGS": ", ".join(_n(x) for x in p.ratings_kw), "RATINGS_SOURCE": p.ratings_source, "EFFICIENCY_SOURCES": sources,
                "TABLE": "\n".join(table), "TOTAL_MOTOR": _n(sum(d.motor_kw or 0 for m, d in r)),
                "OPEN_MATTERS": "\n".join(f"- {x}" for x in matters + [w["matters"]["curves"]])}

    def serialize(self, p, r):
        return dict(machines=[dict(tag=m.tag, motor_kw=d.motor_kw) for m, d in r])

    def blockers(self, p, r):
        missing = [m.tag for m, d in r if d.motor_kw is None]
        return [words()["matters"]["no_rating"].format(tags=", ".join(missing), largest=_n(p.ratings_kw[-1]))] if missing else []
