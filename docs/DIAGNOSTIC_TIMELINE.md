# Diagnostic timeline

## December 19, 2026

- Jeep had recently been picked up from the mechanic and initially drove well.
- Check-engine light appeared after returning to San Angelo.
- OBDLink showed:
  - P06DE confirmed
  - P06DE pending
  - P06DE permanent
  - B210A confirmed in the Wireless Control Module
- P06DE first-occurrence freeze-frame data recorded the fault at 3,282 RPM and 83.26 mph with coolant at 213.8°F and module voltage at 14.75 V.
- Oil level on the dipstick appeared a little low/light, but no oil was added without establishing the actual level.
- The mechanic was closed, and the immediate concern was whether the Jeep was safe for the planned West Virginia road trip.

## Before the December 20 CSV sessions

- Enhanced dashboard PIDs produced valid-looking oil readings:
  - 63.8 psi identified by the user as a driving value
  - approximately 30 psi identified by the user as idle values
  - lowest captured screenshot value 23.8 psi at 217.4°F oil temperature
- Oil temperature rose from 201.2°F to 217.4°F during the captured sequence.
- Coolant rose from 203°F to 212°F.

## December 20, 2026 CSV sessions

1. **06:38–09:47** — approximately 189 minutes. Maximum coolant 226.4°F. Oil CSV fields unavailable.
2. **10:43–12:32** — approximately 109 minutes. Maximum coolant 215.6°F. MIL-distance PID ended near 128 miles.
3. **14:06–15:27** — approximately 80 minutes. Maximum coolant 217.4°F. Session began at low speed after a fuel refill.
4. **15:31–17:19** — approximately 108 minutes. Maximum coolant 228.2°F during low-speed operation; about 8.7 minutes above 220°F.
5. **17:45–18:00** — approximately 14.5 minutes. Maximum coolant 215.6°F. MIL-distance PID ended near 359 miles.

Throughout the CSV sessions, populated running-voltage values remained between 13.526 and 14.901 V. No under-13.5-V running interval was recorded.

## Evidence still needed

- Complete all-module scan after the trip and before clearing codes
- Any accompanying oil-pressure sensor codes (P0520/P0521/P0522/P0523/P1524)
- Oil level measured using the owner's-manual procedure
- Battery resting and cranking voltage plus load-test result
- Technician's mechanical oil-pressure verification, if the OEM diagnostic tree calls for it
- Repair invoice/work order describing what was recently performed
