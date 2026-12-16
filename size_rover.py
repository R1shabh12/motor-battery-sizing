"""Estimate wheel torque, speed and energy for a small civilian ground rover."""
import argparse
import json
from math import cos, isfinite, pi, radians, sin
from pathlib import Path


def estimate(mass_kg, slope_deg, rolling_coefficient, wheel_radius_m,
             speed_m_s, driven_wheels, motor_to_wheel_ratio, drive_efficiency,
             pack_wh, usable_fraction, auxiliary_w, design_margin=1.5):
    strictly_positive = [mass_kg, wheel_radius_m, speed_m_s, motor_to_wheel_ratio,
                         drive_efficiency, pack_wh, usable_fraction, design_margin]
    if any(not isfinite(v) or v <= 0 for v in strictly_positive):
        raise ValueError("Mass, radius, speed, ratio, energy and efficiencies must be positive.")
    if (type(driven_wheels) is not int or driven_wheels < 1 or
        not 0 <= slope_deg < 90 or not 0 <= rolling_coefficient <= 1 or
        not 0 < drive_efficiency <= 1 or not 0 < usable_fraction <= 1 or
        not isfinite(auxiliary_w) or auxiliary_w < 0 or design_margin < 1):
        raise ValueError("Invalid wheel count, slope, rolling coefficient, efficiency, margin or auxiliary load.")
    theta = radians(slope_deg)
    force_n = mass_kg * 9.81 * (sin(theta) + rolling_coefficient*cos(theta))
    wheel_nm = force_n * wheel_radius_m / driven_wheels
    wheel_rpm = speed_m_s / (2*pi*wheel_radius_m) * 60
    load_w = force_n * speed_m_s / drive_efficiency + auxiliary_w
    if load_w == 0:
        raise ValueError("Runtime is undefined for this zero-load idealization.")
    return {
        "tractive_force_n": force_n,
        "nominal_wheel_torque_nm_each": wheel_nm,
        "sizing_wheel_torque_nm_each": wheel_nm * design_margin,
        "wheel_rpm": wheel_rpm,
        "motor_rpm": wheel_rpm * motor_to_wheel_ratio,
        "estimated_pack_draw_w": load_w,
        "constant_load_runtime_h": pack_wh * usable_fraction / load_w,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("scenario", help="JSON input; see sample.json")
    a = p.parse_args()
    try:
        result = estimate(**json.loads(Path(a.scenario).read_text(encoding="utf-8")))
    except (OSError, TypeError, ValueError) as e:
        p.error(str(e))
    print(json.dumps({k: round(v, 3) for k, v in result.items()}, indent=2))


if __name__ == "__main__":
    main()
