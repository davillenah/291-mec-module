"""Power of a pump or fan at its duty point. Pure: SI units, no formatting."""
from dataclasses import dataclass

STANDARD_GRAVITY = 9.80665  # m/s2, the conventional value


@dataclass(frozen=True)
class Duty:
    hydraulic_kw: float
    shaft_kw: float
    required_kw: float  # shaft power times the motor margin
    motor_kw: object  # smallest declared rating not below the required power; None when none is large enough


def hydraulic_power_w(kind, flow_m3_s, density_kg_m3, head_m=None, pressure_pa=None):
    """P = rho g Q H for a pump on head, P = Q dp for a fan on pressure."""
    if kind == "pump":
        return density_kg_m3 * STANDARD_GRAVITY * flow_m3_s * head_m
    return flow_m3_s * pressure_pa


def duty(item, ratings_kw, margin):
    hydraulic = hydraulic_power_w(item.kind, item.flow_m3_h / 3600, item.density_kg_m3, item.head_m, item.pressure_pa) / 1000
    shaft = hydraulic / item.efficiency
    required = shaft * margin
    return Duty(hydraulic, shaft, required, next((r for r in sorted(ratings_kw) if r >= required), None))
