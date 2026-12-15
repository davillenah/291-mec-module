"""MEC-MC-01: hydraulic and shaft power of pumps and fans, and their motor."""
import json
import unittest

from mechanicalharness.core.errors import ParameterError
from mechanicalharness.modules.rotating_duty import domain, parameters
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "plant-utilities" / "inputs" / "rotating-duty.json").read_text(encoding="utf-8"))


class DutyTest(unittest.TestCase):
    def setUp(self):
        self.p = parameters.parse(RAW)
        self.found = {m.tag: domain.duty(m, self.p.ratings_kw, self.p.motor_margin) for m in self.p.machines}

    def test_pump_power_is_rho_g_q_h(self):
        d = self.found["P-101"]
        self.assertAlmostEqual(d.hydraulic_kw, 998 * 9.80665 * 60 / 3600 * 32 / 1000)
        self.assertAlmostEqual(d.shaft_kw, d.hydraulic_kw / 0.72)
        self.assertAlmostEqual(d.required_kw, d.shaft_kw * 1.15)
        self.assertEqual(d.motor_kw, 11)  # 8.34 kW required: 7.5 is not enough

    def test_fan_power_is_q_dp(self):
        self.assertAlmostEqual(self.found["V-201"].hydraulic_kw, 9000 / 3600 * 450 / 1000)

    def test_no_rating_large_enough_is_said_not_guessed(self):
        big = parameters.Machine("P-9", "pump", "x", 500, 1000, 80, None, 0.7, "x")
        self.assertIsNone(domain.duty(big, self.p.ratings_kw, 1.15).motor_kw)

    def test_a_pump_needs_its_head_and_a_kind_must_be_known(self):
        raw = json.loads(json.dumps(RAW))
        del raw["machines"][0]["head_m"]
        with self.assertRaises(ParameterError):
            parameters.parse(raw)
        raw = json.loads(json.dumps(RAW))
        raw["machines"][0]["kind"] = "turbine"
        with self.assertRaises(ParameterError):
            parameters.parse(raw)


if __name__ == "__main__":
    unittest.main()
