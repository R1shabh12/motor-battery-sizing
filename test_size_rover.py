import json
import unittest
from pathlib import Path
from size_rover import estimate


class SizingTests(unittest.TestCase):
    def setUp(self):
        self.params = json.loads(Path(__file__).with_name("sample.json").read_text())

    def test_flat_ground_hand_calculation(self):
        self.params["slope_deg"] = 0
        r = estimate(**self.params)
        self.assertAlmostEqual(r["tractive_force_n"], 4*9.81*0.05)
        self.assertAlmostEqual(r["nominal_wheel_torque_nm_each"], 4*9.81*0.05*0.05/2)

    def test_slope_and_margin(self):
        a = estimate(**self.params)
        self.params["slope_deg"] += 5
        b = estimate(**self.params)
        self.assertGreater(b["sizing_wheel_torque_nm_each"], a["sizing_wheel_torque_nm_each"])
        self.assertLess(b["constant_load_runtime_h"], a["constant_load_runtime_h"])
        self.assertAlmostEqual(a["sizing_wheel_torque_nm_each"], a["nominal_wheel_torque_nm_each"]*1.5)

    def test_invalid_efficiency(self):
        self.params["drive_efficiency"] = 1.1
        with self.assertRaises(ValueError):
            estimate(**self.params)


if __name__ == "__main__":
    unittest.main()
