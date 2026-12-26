# Marine battery pack sizing and trade-off analysis

A simplified engineering tool for comparing series/parallel lithium iron phosphate (LFP) cell configurations. Inspired by an earlier marine battery design team project, this is a new, independent calculation and does not contain the team's report, design files, test data, or claims.

## Model

Given nominal cell voltage, cell energy capacity, cell mass, desired pack voltage and usable-energy target, calculate the integer series and parallel cell counts. Report nominal voltage, usable energy, estimated pack mass and usable specific energy under explicit mass and depth-of-discharge assumptions.

```bash
python sizing.py --voltage 48 --energy 5
python -m unittest discover -s tests
```

The default example uses **illustrative**, not vendor-verified, 3.2 V, 50 Ah, 1.2 kg cells, 80% usable energy and a 20% packaging mass allowance. Vary those inputs to explore trade-offs.

## Illustrative output

For a 48 V nominal voltage and minimum 5 kWh usable energy, the example computes 15 series × 3 parallel cells (45 total), 5.76 kWh usable energy, 64.8 kg modeled mass, and 88.9 Wh/kg usable specific energy. These are model outputs based on the hypothetical inputs above, not measured pack specifications.

## Limitations

A real marine system also requires manufacturer limits, current and thermal design, wiring protection, BMS behavior, enclosure design, charging and marine electrical safety. Neither this example nor the calculated cell count is a qualified battery design. This tool is intended for engineering education and preliminary energy/mass comparison only.

Author: Samir Bayramzada.
