"""Inputs of the duty: the machines with their duty point and efficiency, the motor margin and the motor ratings."""
from dataclasses import dataclass

from mechanicalharness.core.errors import ParameterError
from mechanicalharness.core.parameters import ParameterReader

KINDS = ("pump", "fan")


@dataclass(frozen=True)
class Machine:
    tag: str
    kind: str
    service: str
    flow_m3_h: float
    density_kg_m3: float
    head_m: object  # pumps
    pressure_pa: object  # fans
    efficiency: float
    efficiency_source: str


@dataclass(frozen=True)
class Parameters:
    machines: tuple
    motor_margin: float
    margin_source: str
    ratings_kw: tuple
    ratings_source: str


def _machine(x):
    kind = x.text("kind")
    if kind not in KINDS:
        raise ParameterError(f"{x._where('kind')}: {kind!r} is not one of {', '.join(KINDS)}")
    head = x.number("head_m", 0.01, 5000) if kind == "pump" else None
    pressure = x.number("pressure_pa", 1, 100000) if kind == "fan" else None
    return Machine(x.text("tag"), kind, x.text("service"), x.number("flow_m3_h", 1e-6), x.number("density_kg_m3", 0.01, 25000),
                   head, pressure, x.number("efficiency", 0.01, 1), x.text("efficiency_source"))


def parse(raw):
    root = ParameterReader(raw, "rotating-duty")
    motor = root.section("motor")
    machines = tuple(_machine(x) for x in root.items("machines"))
    tags = [m.tag for m in machines]
    if not machines or len(set(tags)) != len(tags):
        raise ParameterError("rotating-duty.machines: at least one machine, each with its own tag")
    ratings = tuple(sorted(motor.series("ratings_kw")))
    if not ratings or ratings[0] <= 0:
        raise ParameterError("rotating-duty.motor.ratings_kw: positive ratings")
    return Parameters(machines, motor.number("margin", 1, 3), motor.text("margin_source"), ratings, motor.text("ratings_source"))
