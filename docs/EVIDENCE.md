# Test status

The DC calculation and schedule tests run locally and in GitHub Actions. The component
list and wiring are preliminary. Ampacity, SCCR, protection coordination and physical
inspection are unfinished.

## Reproduce the results

Run `python -m unittest discover -s tests -v`, then `python demo.py` from the repository
root. The saved local log is [verification.txt](../results/verification.txt).
[GitHub Actions](https://github.com/kirbasaylin/industrial-control-panel-rig/actions) runs the same commands.

CSV/JSON outputs are model results. The PNG figure summarizes those outputs.
The [design notes](DESIGN.md) record assumptions; the [commissioning plan](COMMISSIONING.md)
lists the hardware work still needed.

No physical commissioning or safety certification has been completed for this project.
