# Jeep OBD-II Trip Analysis — December 20, 2026

Road trip logs with active MIL (Malfunction Indicator Lamp). Data from five sequential OBD-II CSV sessions covering ~8.3 hours and ~360 miles with the check engine light on.

## Trip Overview

| File | Duration | Max Speed | Avg Speed | Max Coolant | MIL Miles | Fuel Start→End | Route (approx) |
|------|----------|-----------|-----------|-------------|-----------|------------------|----------------|
| 063829 | 3.16 hrs | 83.9 mph | 67.6 mph | 226.4°F | 0.0 | 93% → 16% | 31.46N 100.45W → 32.74N 97.80W |
| 104355 | 1.82 hrs | 84.5 mph | 70.5 mph | 215.6°F | 128.0 | 93% → 47% | 32.72N 97.58W → 33.12N 95.63W |
| 140647 | 1.34 hrs | 80.8 mph | 71.7 mph | 217.4°F | 223.7 | 94% → 61% | 33.12N 95.63W → 33.46N 94.20W |
| 153123 | 1.80 hrs | 83.3 mph | 60.0 mph | 228.2°F | 329.9 | 60% → 24% | 33.47N 94.19W → 34.35N 92.89W |
| 174535 | 0.24 hrs | 86.4 mph | 62.8 mph | 215.6°F | 359.2 | 18% → 12% | 34.48N 92.72W → 34.61N 92.53W |

**Total approximate distance with MIL on: ~360 miles.**

## Key Observations from Live Data

- **Coolant temperature**: Peaked at 228.2°F. Typical operating range for most Jeeps is 195–220°F depending on thermostat rating. Sustained or frequent peaks near 228°F warrant checking thermostat, cooling system, and radiator flow.
- **Catalyst temperatures**: 1600–1690°F range on highway — normal for loaded operation.
- **O2 sensors (mean voltages)**:
  - Upstream (B1S1 / B2S1): ~0.50–0.58 V — switching behavior present.
  - Downstream (B1S2 / B2S2): ~0.62–0.65 V — relatively elevated and stable. Downstream sensors should sit lower/more stable if cats are efficient; elevated readings can indicate catalyst inefficiency or rich condition.
- **Load / throttle / RPM**: Consistent highway cruise. No obvious misfire signatures in the sampled data (RPM relatively steady at speed).
- **Fuel level**: Multiple fill-ups implied across segments. No continuous fuel pressure data in these PIDs.
- **EVAP purge**: Active in several logs (commanded values often 50–66%).
- **No freeze-frame or DTC codes** in these logs — only live PIDs. Actual trouble codes are required for precise diagnosis.

## Common Jeep Check Engine Light Causes (Relevant to This Data)

Based on typical Jeep (Wrangler, Grand Cherokee, Cherokee, etc.) issues that match the observed parameters:

1. **Catalytic Converter Efficiency (P0420 / P0430)**  
   Most frequent serious cause once O2 sensors are ruled out. Downstream O2 voltages that stay high can support this. Replacement is expensive; verify sensors and exhaust leaks first.

2. **Oxygen Sensor Failure (upstream or downstream)**  
   Aging sensors, contamination, or heater circuit issues. Upstream sensors fail more often on high-mileage vehicles. Common codes: P0130–P0167 family.

3. **EVAP System (P0440, P0455, P0456, etc.)**  
   Loose/faulty gas cap is the cheapest and most common fix. Also purge valve, ESIM, canister, or hoses. Purge activity was visible in the logs.

4. **Coolant Thermostat (P0128 or related)**  
   Stuck-open or slow-to-close thermostat. Elevated or inconsistent coolant temps can trigger this. Check if the engine reaches proper temp quickly and holds it.

5. **Ignition / Misfire (P0300 series)**  
   Less obvious in these highway logs, but worth checking plugs/coils if codes point that way. Can destroy cats if ignored.

6. **Other**: MAP/MAF, fuel trims (not fully visible here), oil pressure sensor (Pentastar common), wiring/connectors.

## Recommended Next Steps for Repair

1. **Pull the actual DTCs** with a proper scan tool (not just live data). Note pending vs confirmed, and freeze frame.
2. Check gas cap seal and tighten; clear codes and retest if EVAP is suspected.
3. Graph O2 sensor response under load and at idle. Upstream should switch rapidly; downstream should be flatter and lower if cats are good.
4. Inspect cooling system: thermostat, radiator, fans, coolant level/condition. Address the 228°F peaks.
5. Smoke test EVAP if codes point there.
6. Check for exhaust leaks upstream of the cats (can skew O2 readings).
7. Fuel trims (short/long term) if available on a better scanner — rich or lean bias is diagnostic.

## Data Files

Raw CSVs are large. Summary statistics are in `summary.json`. Original logs contain columns including:

- Calculated load, absolute load
- Coolant temp, oil temp, catalyst temp
- MAP, RPM, vehicle speed, throttle position
- Four O2 sensor voltages
- EVAP purge command, fuel level, baro
- Control module voltage
- GPS latitude/longitude

## Disclaimer

This is observational analysis of live data only. It is **not** a diagnosis. Actual repair requires the specific trouble codes, vehicle year/model/engine, and proper testing. Always verify with a qualified technician.

---

Generated from OBD-II logs dated 2026-12-20.
