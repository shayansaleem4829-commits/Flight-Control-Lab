# Project Flight — iPhone accelerometer experiments

**Date:** 27 December 2026  
**Programme:** Operation Prometheus / Project Flight  
**Instrument:** iPhone 17 Pro running phyphox, using the "Acceleration with g" experiment.  
**Status:** Sensor recording and offline analysis completed. No drone hardware or flight control was tested.

## Aim

Measure three-axis acceleration with a MEMS accelerometer, calculate the vector magnitude, compare a stationary measurement to standard gravity, and learn to interpret transient peaks.

## Results (recalculated from the recorded measurements)

| Experiment | Samples | Recorded time span | Mean magnitude | Median magnitude | Peak magnitude | Peak experiment time |
|---|---:|---:|---:|---:|---:|---:|
| F-001A stationary reference | 2,376 | 23.8100 s | 9.7887 m/s² | 9.7887 m/s² | 9.8144 m/s² | 7.5182 s |
| F-001B movement | 4,354 | 43.6422 s | 11.6843 m/s² | 9.8131 m/s² | 102.9225 m/s² | 41.5650 s |
| F-001C movement | 4,926 | 49.3937 s | 15.1667 m/s² | 9.8656 m/s² | 346.8788 m/s² | 8.8442 s |

The corresponding peak-to-standard-gravity ratios are 1.0008, 10.4952 and 35.3718 respectively. These are **sensor acceleration magnitudes**, not measurements of a human subject's g-load. Standard gravity 9.80665 m/s² is a reference constant, not a locally calibrated measurement.

### Experiment F-001A

- Original source: Acceleration with g 2026-12-27 14-49-43.xlsx, subsequently converted to acceleration.csv for analysis.
- Smartphone was placed stationary and approximately horizontal.
- Average vector magnitude: 9.7887 m/s², approximately 0.18% lower than standard gravity.
- Mean components: x = -0.0155, y = 0.3036, z = 9.7840 m/s².
- Interpretation: largely stable reading, consistent with stationary conditions.

### Experiment F-001B

- Original source: Acceleration with g 2026-12-27 14-57-36.zip, worksheet Raw Data.csv.
- Mostly near 1 g in magnitude, with short high-amplitude excursions.
- Mean 11.6843 m/s² exceeds median 9.8131 m/s² because brief high readings affect the mean.
- Largest recorded magnitude 102.9225 m/s² at experiment time 41.5650 s.
- Exact physical cause is **not established** (possible abrupt movement, shock, or sensor artefact).

### Experiment F-001C

- Original source: Acceleration with g 2026-12-27 15-03-38.zip, worksheet Raw Data.csv.
- Mean 15.1667 m/s² versus median 9.8656 m/s².
- Largest recorded magnitude 346.8788 m/s² at experiment time 8.8442 s.
- Export metadata records pauses and resumptions; quoted duration is last-minus-first **experiment time**, excluding paused intervals.
- Extreme readings warrant interpretation and sensor-range checks before drawing physical conclusions.

## Calculation method

Given x, y and z acceleration in m/s², calculate magnitude as:

a_magnitude = sqrt(ax² + ay² + az²)

Calculate the mean, median, maximum and timestamp of the maximum. No smoothing, clipping or deletion of outliers was applied. Results in data/experiment_summary.csv are rounded.

## Reproducing locally

Use python/analyze_acceleration.py on a phyphox ZIP containing Raw Data.csv, or on a phyphox CSV. Run python -m pip install -r python/requirements.txt first. See the root README for examples.

## Limitations

- The experiment was not an IMU calibration and did not measure orientation, angular velocity, drone stability or flight performance.
- Neither a 10.50-g nor a 35.37-g transient proves a physical impact or a corresponding force experienced by a person.
- The original raw iPhone files and device metadata have **not** been added to this public repository. Preserve the source exports locally and upload only after intentionally reviewing their metadata.
- Do not repeat large peaks by dropping, throwing or striking the phone.

## Relevance to Project Flight

A motion-control system uses inertial measurements along with estimation and validation. This exercise establishes an entry point into vector magnitude, experimental sampling, noisy signals, transients and reproducible processing. The next planned experiment will examine gyroscope measurements using gentle, controlled rotations.
