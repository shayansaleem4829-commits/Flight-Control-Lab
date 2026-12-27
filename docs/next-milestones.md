# Project Flight — next verified milestones

**Update:** 27 December 2026

Project Flight is the permanent project name. Its long-term educational trajectory is to study sensor systems, control software, simulation and, subject to supervision, appropriately scoped unarmed educational UAV research.

## Evidence-based status

- **Completed and tested:** Arduino Uno Blink programme (6 October 2026); Python installation and executable script on Windows (27 December 2026); iPhone accelerometer data recording and offline Python analysis (27 December 2026).
- **Prepared but not verified:** Arduino MPU6050 reader sketch, IMU connection notes and physical sensor communication.
- **Not attempted or verified:** sensor fusion, PID response tests, propulsion hardware, physical flight, navigation.

## Near-term learning milestones

1. **F-002: Gyroscope observation.** Record safe, gentle handheld rotations using phyphox; learn angular velocity units and contrast rotation with acceleration. Deliver a plotted dataset and written interpretation.
2. **F-003: Orientation mathematics.** Use synthetic or stationary IMU data to explore coordinate systems, vector projections, pitch, roll and the limits of accelerometer-only tilt estimates.
3. **F-004: Signal integrity.** Compare raw and filtered example signals offline. Evaluate noise, delay, outliers and accelerometer range limitations; never assume every spike is physical.
4. **F-005: Software-only feedback.** Create and test a simplified proportional/PID control simulation; measure error and settling time without a physical propeller.
5. **MPU6050 verification.** If the correct board and supervision are available, document its specific electrical requirements, actual sensor identity, verified communication and reproducible readings.
6. **Engineering review.** Before any physical aircraft experimentation, secure qualified supervision, appropriate site permissions and a documented safety review.

## Documentation standards

- Separate TESTED / PREPARED / PLANNED status in all logs.
- Keep original instrument exports safe and record units, source filenames, method and known uncertainties.
- Never represent simulated results as real flight results.
- Include source code, run instructions, failure notes and observed outputs for each completed milestone.
- Project outcomes are for education and civilian research; no weapons or targeting features.
