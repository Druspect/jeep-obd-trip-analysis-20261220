# 2015 Jeep Wrangler — OBD diagnosis and December 20, 2026 trip logs

This repository preserves the evidence for the Jeep's active check-engine-light investigation, with special attention to **P06DE — Engine Oil Pressure Control Circuit Stuck On**. It separates valid enhanced-PID readings from unsupported values in the exported CSV logs.

## Current findings

- **P06DE** was shown as **confirmed, pending, and permanent**.
- **B210A — System Voltage Low** was shown as confirmed in the Wireless Control Module.
- Before CSV recording began, OBDLink displayed plausible enhanced-PID oil readings: **23.8–63.8 psi** and **201.2–217.4°F**.
- All five later CSV exports show exactly `0` for both `Engine Oil Pressure` and `Engine Oil Temperature` in every sample. Those columns were not populated by that logging profile and **must not be interpreted as zero physical oil pressure**.
- During 8.3 hours of CSV logging, control-module voltage was **13.526–14.901 V** when populated. The logs did not reproduce an active low-charging-voltage condition.
- Coolant was usually near **212–214°F**. The maximum was **228.2°F**, occurring at about **5 mph / 1,044 RPM**. One session accumulated about **8.7 minutes above 220°F**, including **3.0 minutes at or above 225°F**.

## Valid oil readings captured before the CSV sessions

The screenshot order and values are preserved in [`docs/BASELINE_VALUES.md`](docs/BASELINE_VALUES.md).

| Evidence | Oil pressure | Oil temperature | Coolant | Fuel |
|---|---:|---:|---:|---:|
| `40322.jpg` | 34.8 psi | 201.2°F | 203°F | 85.9% |
| `40323.jpg` | 63.8 psi | 203.0°F | 203°F | 85.9% |
| `40325.jpg` | 30.7 psi | 204.8°F | 203°F | 84.7% |
| `40326.jpg` | 23.8 psi | 217.4°F | 212°F | 82.7% |

The user identified the roughly **63.8 psi** reading as driving pressure and the roughly **30 psi** readings as idle pressure. The screenshots themselves do not display RPM or vehicle speed, so that operating context is recorded as user-supplied context rather than inferred sensor data.

## CSV trip overview

| Log start | Duration | First valid speed / RPM | First 60-sec coolant | Coolant max | Voltage range | MIL-distance end |
|---|---:|---:|---:|---:|---:|---:|
| 06:38:29 | 189.4 min | 67.7 mph / 2,670 | 212.0°F | 226.4°F | 14.391–14.901 V | 0.0 mi* |
| 10:43:55 | 108.9 min | 74.6 mph / 2,929 | 212.0°F | 215.6°F | 14.206–14.746 V | 128.0 mi |
| 14:06:47 | 80.2 min | 2.5 mph / 970 | 192.2°F | 217.4°F | 13.974–14.638 V | 223.7 mi |
| 15:31:23 | 107.8 min | 72.7 mph / 2,858 | 210.2°F | 228.2°F | 13.526–14.669 V | 329.9 mi |
| 17:45:35 | 14.5 min | 77.7 mph / 3,050 | 212.0°F | 215.6°F | 14.144–14.669 V | 359.2 mi |

\*The MIL-distance PID remained at zero during the first session and began accumulating in the next session. That does not mean the MIL was off throughout the first log.

Detailed, reproducible statistics are in [`summary.json`](summary.json). The parser is in [`scripts/analyze_jeep_logs.py`](scripts/analyze_jeep_logs.py).

## What the evidence means

### P06DE

P06DE is a control-circuit/performance fault, not proof that oil pressure was literally zero. An FCA technical tip for P06DD/P06DE says the most likely cause is the oil-pump solenoid, which is part of the oil-pump assembly. It says to replace the oil-pressure switch before the pump only when an oil-pressure-sensor-related code such as P0520, P0521, P0522, P0523, or P1524 is also present. Applicability and the current OEM diagnostic procedure still need to be confirmed for this VIN.

This evidence supports checking the actual code set, wiring/connector, commanded oil-pressure mode, and mechanical pressure before authorizing parts. It does not support replacing the pressure sensor solely because P06DE is present.

### B210A

The live trip logs show normal charging voltage once the engine was running. B210A may therefore represent a brief earlier voltage drop, a weak battery/connection during starting, or a module-specific power-feed issue that was not active during these logs. Battery load testing, terminal/ground inspection, and cranking-voltage capture remain appropriate.

### Coolant

The 228.2°F peak occurred during low-speed operation, which can be consistent with traffic or heat soak. Because the elevation persisted for several minutes in one session, coolant level/condition, fan operation, radiator airflow, and thermostat behavior deserve inspection. The CSV evidence alone does not establish overheating or a failed thermostat.

## Safety stop conditions

The 2015 Wrangler owner's manual says that if the **oil-pressure warning light** illuminates while driving, stop and shut the engine off as soon as possible and do not operate it until the cause is corrected. The manual separately notes that this warning does not indicate the oil level; oil level must be checked at the dipstick.

Also stop for new knocking/ticking that worsens, a valid oil-pressure reading collapsing toward zero, a temperature warning/gauge at the hot limit, steam or coolant loss, or a flashing MIL with severe misfire.

## Recommended shop handoff

1. Confirm oil level on level ground using the owner's-manual procedure; record quantity added, if any.
2. Scan every module and save active, pending, stored, and permanent codes plus freeze-frame data.
3. Specifically note whether P0520/P0521/P0522/P0523/P1524 accompanies P06DE.
4. Follow the OEM P06DE diagnostic tree: inspect wiring/connectors, verify commanded pressure mode and sensor plausibility, and mechanically verify pressure when required.
5. Load-test the battery and record resting, cranking, and running voltage; inspect battery terminals and primary grounds for B210A.
6. Check cooling-system level/condition and verify fan and thermostat behavior because of the low-speed 228.2°F peak.
7. Clear codes only after recording them and completing the repair; then confirm whether pending/confirmed P06DE returns under comparable conditions.

## Data and privacy

The raw CSV files contain exact GPS coordinates and are therefore not committed to this **public** repository. Their names, row counts, derived values, and reproducible analysis are preserved here. A sanitized raw-data upload can be added after exact location columns are removed, or the repository can be made private before uploading originals.

## Primary references

- [FCA GPOP technical tip for P06DD/P06DE (NHTSA copy)](https://static.nhtsa.gov/odi/tsbs/2016/MC-10066164-0335.pdf)
- [2015 Jeep Wrangler Owner's Manual (Mopar)](https://vehicleinfo.mopar.com/assets/publications/en-us/Jeep/2015/Wrangler/255.pdf)

## Repository files

- `README.md` — current evidence-backed overview and shop handoff
- `docs/BASELINE_VALUES.md` — pre-CSV screenshot transcription and interpretation limits
- `docs/DIAGNOSTIC_TIMELINE.md` — event and evidence timeline
- `docs/DTC_NOTES.md` — code status and evidence-based diagnostic notes
- `summary.json` — detailed per-session metrics and PID availability
- `scripts/analyze_jeep_logs.py` — reproducible CSV parser

This repository documents observations and does not replace the OEM service procedure or hands-on diagnosis.
