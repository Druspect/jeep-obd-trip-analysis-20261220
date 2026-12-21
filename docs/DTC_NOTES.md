# DTC notes

## P06DE — Engine Oil Pressure Control Circuit Stuck On

Observed status:

- Confirmed
- Pending
- Permanent

The fault was not a one-time app artifact because it appeared in multiple DTC status categories. A permanent code normally remains until the OBD system confirms the fault has been repaired through its required monitor cycles; clearing codes alone does not necessarily erase it.

An FCA GPOP technical tip for P06DD/P06DE states that the most likely cause is the oil-pump solenoid, which is integral to the oil-pump assembly. It says to replace the pressure switch before the pump only if P0520, P0521, P0522, P0523, or P1524 is also pending, active, or stored. This tip is useful diagnostic context, but vehicle/VIN applicability and the current OEM service procedure must be confirmed.

Evidence in this case:

- Valid enhanced-PID oil-pressure readings existed before CSV logging: 23.8–63.8 psi.
- The P06DE first-occurrence freeze frame was at 3,282 RPM, 83.26 mph, 213.8°F coolant, and 14.75 V.
- The later generic CSV oil-pressure and oil-temperature columns were 100% zero and are classified as unsupported/unavailable.
- No P0520-series companion code is visible in the supplied screenshots.

Do not conclude from the CSV zeros that the engine ran for hours at zero oil pressure; that is incompatible with the valid earlier readings and the behavior of the other logged PIDs.

## B210A — System Voltage Low

Observed status: confirmed in the Wireless Control Module.

Evidence in this case:

- P06DE freeze-frame module voltage: 14.75 V.
- CSV running-voltage range: 13.526–14.901 V.
- No populated running-voltage interval below 13.5 V was recorded.

This supports treating B210A as intermittent or historical unless it returns. Appropriate checks are battery state/load testing, cranking-voltage capture, terminal and ground inspection, and inspection of the WCM power feeds if the code returns.

## Code-clearing note

Before clearing codes, save:

- module name
- code status
- freeze frame
- occurrence count, if available
- odometer/time information

After repair, monitor pending and confirmed status. A permanent code may require successful monitor cycles before it disappears.

## References

- [FCA GPOP technical tip for P06DD/P06DE](https://static.nhtsa.gov/odi/tsbs/2016/MC-10066164-0335.pdf)
- [2015 Jeep Wrangler Owner's Manual](https://vehicleinfo.mopar.com/assets/publications/en-us/Jeep/2015/Wrangler/255.pdf)
