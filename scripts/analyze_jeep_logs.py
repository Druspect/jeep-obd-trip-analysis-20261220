#!/usr/bin/env python3
"""Summarize OBDLink CSV logs without treating unsupported zero-only PIDs as data."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


IMPORTANT = {
    "rpm": "Engine RPM (RPM)",
    "speed_mph": "Vehicle speed (MPH)",
    "coolant_f": "Engine coolant temperature (°F)",
    "oil_pressure_psi": "Engine Oil Pressure (psi)",
    "oil_temp_f": "Engine Oil Temperature (°F)",
    "module_voltage_v": "Control module voltage (V)",
    "fuel_level_pct": "Fuel level input (%)",
    "load_pct": "Calculated load value (%)",
    "throttle_pct": "Absolute throttle position (%)",
    "map_psi": "Intake manifold absolute pressure (psi)",
    "ambient_f": "Ambient air temperature (°F)",
    "intake_air_f": "Intake air temperature (°F)",
    "catalyst_f": "Catalyst temperature (Bank 1 Sensor 1) (°F)",
    "mil_distance_miles": "Distance traveled while MIL is activated (miles)",
}


def read_log(path: Path) -> tuple[str, pd.DataFrame]:
    with path.open("r", encoding="utf-8-sig", errors="replace") as handle:
        start_line = handle.readline().strip()
    start_time = start_line.partition("=")[2].strip() if "=" in start_line else "unknown"
    frame = pd.read_csv(path, skiprows=1)
    frame.columns = [str(c).strip() for c in frame.columns]
    for column in frame.columns:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    # OBDLink writes an artificial all-zero row at time zero. It is not a sensor sample.
    if len(frame) and frame.iloc[0].fillna(0).abs().sum() == 0:
        frame = frame.iloc[1:].copy()
    return start_time, frame


def metric_stats(series: pd.Series) -> dict[str, float | int | bool | None]:
    numeric = pd.to_numeric(series, errors="coerce").dropna()
    nonzero = numeric[numeric != 0]
    return {
        "samples": int(len(numeric)),
        "nonzero_samples": int(len(nonzero)),
        "zero_pct": round(float((numeric == 0).mean() * 100), 2) if len(numeric) else None,
        "available": bool(len(nonzero)),
        "first": round(float(nonzero.iloc[0]), 3) if len(nonzero) else None,
        "min_nonzero": round(float(nonzero.min()), 3) if len(nonzero) else None,
        "median_nonzero": round(float(nonzero.median()), 3) if len(nonzero) else None,
        "max": round(float(numeric.max()), 3) if len(numeric) else None,
    }


def median_values(frame: pd.DataFrame) -> dict[str, float | None]:
    values: dict[str, float | None] = {}
    for key, column in IMPORTANT.items():
        if column not in frame:
            values[key] = None
            continue
        valid = frame[column].dropna()
        # Zero is a valid speed, but the scanner uses zero for unavailable sensor PIDs.
        if key not in {"speed_mph", "mil_distance_miles"}:
            valid = valid[valid != 0]
        values[key] = round(float(valid.median()), 3) if len(valid) else None
    return values


def summarize(path: Path) -> dict:
    start_time, frame = read_log(path)
    time_col = "Time (sec)"
    rpm_col = IMPORTANT["rpm"]
    speed_col = IMPORTANT["speed_mph"]
    valid_running = frame[(frame[rpm_col] > 0) & (frame[time_col] > 0)].copy()
    first_60 = valid_running[valid_running[time_col] <= valid_running[time_col].min() + 60]
    idle = valid_running[(valid_running[speed_col] <= 3) & valid_running[rpm_col].between(500, 1100)]
    driving = valid_running[valid_running[speed_col] >= 30]

    # Approximate duration in each condition from sample-to-sample elapsed time.
    # Cap gaps so pauses in logging do not inflate a threshold duration.
    deltas = valid_running[time_col].diff().clip(lower=0, upper=2).fillna(0)
    coolant_col = IMPORTANT["coolant_f"]
    voltage_col = IMPORTANT["module_voltage_v"]
    duration_flags = {
        "coolant_over_220_seconds": round(float(deltas[valid_running[coolant_col] > 220].sum()), 1),
        "coolant_at_or_over_225_seconds": round(float(deltas[valid_running[coolant_col] >= 225].sum()), 1),
        "module_voltage_under_13_5_seconds": round(float(deltas[(valid_running[voltage_col] > 0) & (valid_running[voltage_col] < 13.5)].sum()), 1),
    }

    max_coolant_row = valid_running.loc[valid_running[coolant_col].idxmax()]

    availability = {}
    for key, column in IMPORTANT.items():
        availability[key] = metric_stats(valid_running[column]) if column in valid_running else None

    lat_col, lon_col = "Latitude (deg)", "Longitude (deg)"
    gps = valid_running[(valid_running[lat_col] != 0) & (valid_running[lon_col] != 0)]

    return {
        "file": path.name,
        "start_time": start_time,
        "samples": int(len(valid_running)),
        "duration_minutes": round(float(valid_running[time_col].max() / 60), 2),
        "earliest_valid_sample": {
            key: availability[key]["first"] if availability[key] else None for key in IMPORTANT
        },
        "first_60_seconds_median": median_values(first_60),
        "idle_median": median_values(idle),
        "idle_samples": int(len(idle)),
        "driving_median": median_values(driving),
        "driving_samples": int(len(driving)),
        "threshold_durations": duration_flags,
        "max_coolant_context": {
            "coolant_f": round(float(max_coolant_row[coolant_col]), 1),
            "speed_mph": round(float(max_coolant_row[speed_col]), 1),
            "rpm": round(float(max_coolant_row[rpm_col]), 0),
            "elapsed_minutes": round(float(max_coolant_row[time_col] / 60), 1),
        },
        "availability": availability,
        "route": {
            "start": [round(float(gps.iloc[0][lat_col]), 5), round(float(gps.iloc[0][lon_col]), 5)] if len(gps) else None,
            "end": [round(float(gps.iloc[-1][lat_col]), 5), round(float(gps.iloc[-1][lon_col]), 5)] if len(gps) else None,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = [summarize(path) for path in args.files]
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
