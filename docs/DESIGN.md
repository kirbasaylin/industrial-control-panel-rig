# Design basis · PNL-001 · Rev A

## Conceptual architecture
Proposed incoming supply: 400 VAC three phase with protective earth. Supply tolerance,
grounding arrangement, available fault current and local requirements remain unknown.
Q0 feeds separate VFD, servo and 24 VDC power supply branches. The PSU input must be
selected to match the actual supply. No neutral-dependent input is assumed.
Controls remain powered for diagnostics when safety-related drive functions act.
The drawings are SVG concept diagrams and CSV schedules, not AutoCAD Electrical DWG files,
construction schematics or a complete wiring package. Device-level power and safety
wiring, terminal counts, branch DC protection, shield termination and bonding remain open.

## DC calculation method
The load schedule totals 7.4 A. A conceptual 10 A supply with 20% capacity reserved provides
8 A usable steady-state capacity. Voltage drop uses copper resistivity 0.0175 Ω·mm²/m
at 20°C and round-trip length: ΔV = I × 2L × ρ / A. The 3% branch-drop target is an internal
design assumption, not an asserted standard requirement. Values exclude the shared
feeder, connection resistance, heating, inrush and supply tolerance.
Areas in the CSV are provisional voltage-drop inputs. They are not approved wire sizes.
Ampacity requires insulation, installation, ambient, bundling, termination ratings and
the applicable rules. Use the smallest permitted conductor only after all checks agree.

## Protection and SCCR decision record
No breaker size or panel SCCR is assigned. Obtain available short-circuit current,
complete power-circuit component ratings and manufacturer tested combinations first.
Evaluate branch protection and any current-limiting effects using the applicable method;
do not infer panel SCCR from the interrupting rating of the main breaker.
Protection coordination requires device curves/settings and drive manufacturer data.
The provided code checks arithmetic and schedule consistency, not these engineering decisions.

## Required design closure
| Topic | Evidence required | Status |
|---|---|---|
| Feeder and disconnect | Nameplate demand and supply/fault data | Open |
| Branch protection | Selected drive/PSU tables and protective-device curves | Open |
| Conductors | Ampacity, drop, derating and terminal compatibility | Drop only |
| Protective bonding | Bonding layout and verification procedure | Open |
| Thermal design | Loss budget, enclosure dimensions and ambient | Open |
| Safety circuit | Risk assessment, architecture and validation | Open |
| Terminal and cable schedule | Final catalog numbers and complete point-to-point wiring | Partial concept |
| Compliance | Applicable editions, full text review and qualified inspection | Not established |

The NFPA 79, IEC 60204-1 and UL 508A references guide the review structure. Their listing
does not establish compliance, certification, a safety integrity level or a performance level.
