# Motor & Battery Sizing

**A first-pass worksheet for a small wheeled rover on a steady incline.**

Start with a use case and translate it into wheel torque and speed before looking at motor catalogues. This tool calculates grade resistance plus rolling resistance, distributes wheel torque evenly across the driven wheels, and estimates the energy demand at a constant speed.

## Run the sample

Requires Python 3.10+, with no third-party packages.

```text
python size_rover.py sample.json
python -m unittest -v
```

| Example input or result | Value |
| --- | ---: |
| Mass / slope / speed | 4 kg / 8° / 0.70 m/s |
| Tractive force | 7.404 N |
| Nominal wheel torque, each of 2 wheels | 0.185 N·m |
| Sizing target with 1.5× torque margin | 0.278 N·m per wheel |
| Wheel speed / motor speed at 30:1 | 134 / 4,011 rpm |
| Estimated electrical load incl. electronics | 11.974 W |
| Idealised runtime at this constant load | 2.967 h |

For a hand check, the nominal torque is `7.404 N × 0.05 m ÷ 2 ≈ 0.185 N·m`. Runtime is usable pack energy divided by estimated power: `44.4 Wh × 0.8 ÷ 11.974 W ≈ 2.97 h`. The margin applies to the torque target, not the steady power used in that runtime calculation.

This assumes uniform loading across driven wheels, an effective lumped drivetrain efficiency, and constant speed. It doesn't account for acceleration, traction limits, motor thermal limits, battery voltage sag, turning, or stalls. Compare the operating point against real datasheets and bench measurements before choosing hardware.
