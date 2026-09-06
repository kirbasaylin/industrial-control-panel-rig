# Machine Control Panel Study

A preliminary electrical design for a small conveyor and servo-indexing station.
The repository contains a power-distribution concept, a component list, DC load and
wire schedules, and a Python calculation for supply capacity and branch voltage drop.

The useful result at this stage is identifying where the design is tight. The remote
I/O branch is close to the chosen drop target, and the supply has limited room for
additional steady-state loads after reserving capacity.

## DC budget

| Item | Calculated value |
|---|---:|
| Total scheduled load | 7.4 A |
| Proposed 24 V supply | 10 A |
| Usable capacity after 20% reserve | 8.0 A |
| Margin below usable capacity | 0.6 A |
| Largest branch drop: remote I/O, A2 | 0.672 V / 2.8% |

![Supply budget and branch voltage drop](assets/trace.png)

The drop calculation uses round-trip conductor length and copper resistivity at 20°C:
`drop = current × 2 × one-way length × resistivity / area`.
The 3% target is a project assumption. Shared feeder drop, connection resistance,
temperature rise and transient loads are not included, so A2 needs another check before
its conductor size is finalized.

## Run the calculations

Python 3.10 or later, standard library only:

```sh
python -m unittest discover -s tests -v
python demo.py
```

Change `data/loads.csv` to try a different load, cable length or conductor area.
The report is written to [calculations.json](results/calculations.json). Eight tests
cover a known voltage-drop case, the supply budget, excessive drop and invalid or
duplicate schedule entries.

## Design files

| File | Contents |
|---|---|
| [Power concept](assets/architecture.svg) | Incoming supply, drive branches and DC distribution |
| [BOM](data/bom.csv) | Component functions and selection items still open |
| [Load schedule](data/loads.csv) | Five DC load groups |
| [Wire schedule](data/wires.csv) | Twelve preliminary supply/return connections |
| [Calculation code](model.py) | Voltage drop, supply budget and schedule checks |
| [Design notes](docs/DESIGN.md) | Assumptions and electrical review items |

## Work still required

The 400 VAC incoming supply is an assumption. Available fault current, exact catalog
numbers, protective-device selection, conductor ampacity and enclosure thermal design
have not been established. No panel SCCR is assigned. The SVG and CSV files are concept
documents, not AutoCAD Electrical drawings or construction wiring instructions.

NFPA 79, IEC 60204-1 and UL 508A are listed as design-review references; compliance has
not been assessed. The [inspection plan](docs/COMMISSIONING.md) lists the remaining
physical checks. See [test status](docs/EVIDENCE.md) and [references](docs/REFERENCES.md).

## Next revision

[480 V supply, 20 A PSU and expanded verification plan](docs/REQUIREMENTS.md). Includes the load-schedule reconciliation and long-branch voltage-drop check.
