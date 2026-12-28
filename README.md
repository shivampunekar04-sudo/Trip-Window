# Trip Window
Why does a slowly moving sensor trigger dozens of interrupts?

## Run
Extract and run inside Trip-Window with Python 3.9+ (standard library).
Replace python3 with py on Windows.

    python3 trip.py
    python3 -m unittest -v

Read sweep.csv or regenerate it with python3 trip.py > sweep.csv.
Try 220 kΩ versus 470 kΩ. The worst transition count rises from 2 to 18.

## Circuit
Drive the inverting input with the sensor. Connect the noninverting input
to a 1.65 V reference through 10 kΩ and to the output through Rfeedback.
Assume 0.1 V low and 3.2 V high. At either output level the switching point
is Vref + (Vout − Vref) × 10k / (10k + Rfeedback) + input offset.
Start high. Equality holds state. Use the high output to calculate the rising trip.

The synthetic signal ramps 1.4 → 1.9 → 1.4 V in 2 mV increments with alternating
±40 mV interference. A fixed 1.65 V threshold toggles 78 times. Only 180, 200
and 220 kΩ of the 13 tested values keep all falling trips within 1.55–1.60 V
and rising trips within 1.70–1.75 V. Each gives two transitions in all 16 cases.

Corners combine ±1% on both resistors, ±10 mV reference error and ±3 mV offset.
Identical percentage changes in both resistors cancel. These are deterministic
endpoint checks. No board was built. The model omits leakage, output loading,
propagation delay and bandwidth. Check actual device limits before layout.
