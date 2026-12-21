# Baseline values captured before CSV logging

These values came from OBDLink dashboard screenshots captured before the five December 20 CSV sessions. They are important because the dashboard used enhanced Jeep/Chrysler PIDs that did return oil-pressure and oil-temperature data, while the later generic CSV export did not.

| Screenshot | Oil pressure | MDS engine-oil temperature | Coolant temperature | Fuel level | Other visible values |
|---|---:|---:|---:|---:|---|
| `40322.jpg` | 34.8 psi | 201.2°F | 203°F | 85.9% | — |
| `40323.jpg` | 63.8 psi | 203.0°F | 203°F | 85.9% | — |
| `40324.jpg` | — | — | — | 85.9% | Fuel rate 0.4 gal/hr; O2 S1 0.84 V; O2 S2 0.73 V |
| `40325.jpg` | 30.7 psi | 204.8°F | 203°F | 84.7% | Incoming-call overlay visible |
| `40326.jpg` | 23.8 psi | 217.4°F | 212°F | 82.7% | — |

## Operating context

The user identified the approximately 63.8-psi value as a driving reading and the approximately 30-psi readings as idle readings. The gauge screenshots do not show speed or RPM, so the repository does not assign an operating condition to each individual image beyond that user-provided statement.

The progression is internally plausible: the oil warmed from 201.2°F to 217.4°F while reported pressure declined from the higher driving value toward the lower hot reading. That is an observation, not proof that the oil-pump control system operated correctly.

## Why the CSV says zero

Across all five CSVs:

- `Engine Oil Pressure (psi)`: 146,915 samples, 100% zero
- `Engine Oil Temperature (°F)`: 146,915 samples, 100% zero

Other PIDs changed normally at the same timestamps. Therefore these two CSV columns are classified as **unavailable/not populated**, not as measured zero values.

## Freeze-frame values captured before the trip logging

The P06DE first-occurrence screenshots show:

- Coolant: 213.8°F
- MAP: 12.91 psi
- RPM: 3,282
- Speed: 83.26 mph
- Ignition advance: 23°
- Intake-air temperature: 68°F
- Absolute throttle: 49.8%
- Engine run time: 2,640 seconds
- Commanded EVAP purge: 0%
- Fuel level: 58.82%
- EVAP vapor pressure: -0.62 inH2O
- Barometric pressure: 13.2 psi
- Control-module voltage: 14.75 V
- Absolute load: 78.82%
- Equivalence ratio: 1.0
- Relative throttle: 40%
- Ambient air: 53.6°F

The 14.75-V freeze-frame value indicates normal running charging voltage at the moment P06DE was recorded. It does not rule out a separate brief low-voltage event that could have set B210A.
