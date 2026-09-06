# Next panel revision

Proposed concept values. This revision has not been applied to the current load schedule,
BOM or drawings, which still describe the earlier 400 VAC / 10 A PSU concept.

## Supply and DC budget

| Parameter | Proposed value |
|---|---:|
| Incoming supply | 480 VAC, three phase |
| Control supply | 24 VDC |
| Main PSU | 24 V / 20 A |
| Steady load target | 9.8 A |
| Peak load estimate | 14.1 A |
| Steady utilization at target | 49% |
| Peak utilization at estimate | 70.5% |
| Unallocated nameplate capacity at steady target | 10.2 A |

The 10.2 A figure is simple nameplate headroom, before derating or a design reserve.
For comparison, retaining the current 20% reserve would leave a 16 A working budget
and 6.2 A of margin at the 9.8 A target. Peak duration, simultaneous loads and supply
overload behavior need definition before assessing the 14.1 A estimate.

## Proposed aggregate groups

| Group | Current |
|---|---:|
| PLC and I/O | 2.4 A |
| HMI | 1.1 A |
| Sensors | 1.8 A |
| Contactors and relays | 1.6 A |
| Safety devices | 0.8 A |
| Miscellaneous auxiliaries | 2.1 A |
| Total | 9.8 A |

## Proposed device schedule

| Device group | Quantity | Each | Total |
|---|---:|---:|---:|
| PLC/CPU | 1 | 0.85 A | 0.85 A |
| Remote I/O | 3 | 0.28 A | 0.84 A |
| HMI | 1 | 1.10 A | 1.10 A |
| Safety controller | 1 | 0.55 A | 0.55 A |
| Photoelectric sensors | 8 | 0.09 A | 0.72 A |
| Proximity sensors | 8 | 0.06 A | 0.48 A |
| Ethernet switch | 1 | 0.42 A | 0.42 A |
| Interposing relays | 8 | 0.05 A | 0.40 A |
| Solenoid valves | 4 | 0.22 A | 0.88 A |
| Indicators | 8 | 0.025 A | 0.20 A |
| Miscellaneous allowance | — | — | 2.36 A |
| Calculated total | | | **8.80 A** |

The detailed schedule is 1 A below the aggregate target. At 8.8 A, a 20 A supply has
44% steady utilization and 11.2 A nameplate headroom. Reconcile the group mapping and
missing load before adopting 9.8 A as the calculated demand. Do not silently enlarge
the miscellaneous allowance to force agreement.

## Long-branch conductor comparison

Assumptions: 25 m one way, 2.2 A, 24 V source, copper resistivity 0.0175 Ω·mm²/m at
20°C, and equal supply/return conductors. Use the existing model's round-trip equation:

`drop = 2 × length × current × resistivity / conductor area`

| Assumed nominal area | Approximate AWG | Drop | Load voltage | Drop percent |
|---|---|---:|---:|---:|
| 0.823 mm² | 18 | 2.339 V | 21.661 V | 9.75% |
| 1.31 mm² | 16 | 1.469 V | 22.531 V | 6.12% |

Both exceed the existing 3% branch target. The supplied 0.92 V and 0.58 V estimates
are not reproduced at 25 m one-way length with these area assumptions. At 10 m one way,
the same equation gives about 0.936 V and 0.588 V, which is close to those estimates.

A 3% target at 25 m and 2.2 A requires at least 2.674 mm² in this simplified calculation.
That is a voltage-drop result only, not a final conductor selection. Actual cable
resistance, temperature, connections, shared feeder drop, ampacity and terminal
compatibility still need checking. Manufacturer resistance varies with construction;
use the selected cable's data sheet rather than treating an AWG label as an exact value.
For an example of manufacturer-specific conductor data, see
[Belden 9405](https://www.belden.com/products/cable/electronic-wire-cable/multi-conductor-cable/9405).

## Preliminary BOM scope

- One main disconnect and a branch-protection assembly
- One 24 V / 20 A PSU, PLC, safety controller, managed switch and HMI
- Three remote I/O modules and two servo drives
- Eight interposing relays and four valve outputs
- Sixteen proximity/photoelectric sensors
- Terminal blocks, PE terminals, DIN rail, wire duct and DC distribution protection

Exact catalog numbers and ratings remain open. The device schedule also lists eight
indicators; include them in the reconciled BOM. Distinguish valve output channels from
physical solenoid coils, and include any drive control loads powered from the DC supply.
Changing to 480 VAC requires reviewing all affected component input ratings and the
power-distribution drawing together.

## Regression plan

| Group | Planned cases |
|---|---:|
| Power budget | 18 |
| Branch voltage drop | 24 |
| Conductor data validation | 12 |
| Load schedule consistency | 10 |
| BOM/load cross-check | 15 |
| Invalid inputs | 9 |
| Total | 88 |

This is a coverage plan, not a PASS report. The current repository has eight test methods.
The schedule discrepancy and incorrect branch-drop estimates provide useful negative
cases for the expanded suite. Implement and run the cases before publishing a pass count.
