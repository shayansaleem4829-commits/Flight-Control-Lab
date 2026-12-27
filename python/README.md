# Python analysis tools — Project Flight

These are educational accelerometer analysis scripts. They do not control an aircraft.

## Install

Install Python, then run:

    python -m pip install -r python/requirements.txt

On Windows, the command may be:

    py -m pip install -r python/requirements.txt

## General-purpose analyzer (recommended)

Analyze an original phyphox "Acceleration with g" ZIP export or its Raw Data.csv:

    py python/analyze_acceleration.py "Acceleration with g 2026-12-27 14-57-36.zip" --output results

    py python/analyze_acceleration.py "acceleration.csv" --output results

This writes a rounded JSON summary and a PNG figure to the output directory. The program recomputes acceleration magnitude from X, Y, Z rather than relying on a precomputed magnitude column.

## Original experiment scripts (preserved)

- gravity.py: the first experiment's original CSV analysis. Run it from a folder containing acceleration.csv.
- prometheus_motion_analysis.py: the second experiment's original ZIP analysis. Run it from a folder containing the ZIP with the indicated filename.

The originals are included for traceability, but the generalized script avoids hard-coded file names and is easier to reuse.

## Sources and privacy

The raw iPhone data files were supplied in the learning conversation, not copied into this public repository. The anonymous aggregate results are recorded in ../data/experiment_summary.csv and described in ../docs/experiments-2026-12-27.md.

Do not interpret brief accelerometer spikes as a person's g-load or as proof of a particular impact.
