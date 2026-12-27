"""Analyse a phyphox 'Acceleration with g' CSV or ZIP export.

Usage:
  python python/analyze_acceleration.py 'my-recording.zip' --output results
  python python/analyze_acceleration.py acceleration.csv --output results

Educational sensor analysis only; not a flight-control or navigation system.
"""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

STANDARD_GRAVITY = 9.80665  # m/s^2; reference, NOT local gravity calibration
AXES = [f'Acceleration {axis} (m/s^2)' for axis in 'xyz']


def load_measurements(source: Path) -> pd.DataFrame:
    if source.suffix.lower() == '.zip':
        with ZipFile(source) as archive:
            filename = next((name for name in archive.namelist()
                             if name.rsplit('/', 1)[-1].lower() == 'raw data.csv'), None)
            if filename is None:
                raise ValueError('ZIP has no Raw Data.csv file')
            with archive.open(filename) as stream:
                return pd.read_csv(stream)
    if source.suffix.lower() == '.csv':
        return pd.read_csv(source)
    raise ValueError('Use a phyphox CSV file or ZIP export')


def analyse(data: pd.DataFrame) -> tuple[pd.Series, pd.Series, dict]:
    required = ['Time (s)', *AXES]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f'Missing required column(s): {missing}; found: {list(data.columns)}')
    if data.empty:
        raise ValueError('The recording contains no measurements')

    values = data[required].apply(pd.to_numeric, errors='raise')
    if not values.notna().all().all():
        raise ValueError('Measurements contain missing or invalid values')
    times = values['Time (s)']
    if len(times) > 1 and (times.diff().iloc[1:] < 0).any():
        raise ValueError('Recording time is not monotonically increasing')

    # Compute magnitude directly from x,y,z to avoid trusting a precomputed field.
    magnitude = (values[AXES].pow(2).sum(axis=1)).pow(0.5)
    peak_idx = magnitude.idxmax()
    stats = {
        'sample_count': int(len(values)),
        'duration_seconds': round(float(times.iloc[-1] - times.iloc[0]), 4),
        'mean_m_s2': round(float(magnitude.mean()), 4),
        'median_m_s2': round(float(magnitude.median()), 4),
        'peak_m_s2': round(float(magnitude.loc[peak_idx]), 4),
        'peak_time_s': round(float(times.loc[peak_idx]), 4),
        'peak_in_standard_g': round(float(magnitude.loc[peak_idx] / STANDARD_GRAVITY), 4),
    }
    return times, magnitude, stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='phyphox Raw Data.csv or ZIP export')
    parser.add_argument('--output', type=Path, default=Path('results'), help='Output folder')
    args = parser.parse_args()

    times, magnitude, stats = analyse(load_measurements(args.source))
    args.output.mkdir(parents=True, exist_ok=True)
    prefix = args.source.stem.replace(' ', '_')
    stats_file = args.output / f'{prefix}_summary.json'
    stats_file.write_text(json.dumps(stats, indent=2) + '\n', encoding='utf-8')

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(times, magnitude, linewidth=0.65, label='Recorded magnitude')
    ax.axhline(STANDARD_GRAVITY, linestyle='--', linewidth=1,
               label='Standard gravity (reference)')
    ax.set(xlabel='Experiment time (s)', ylabel='Acceleration magnitude (m/s²)',
           title=f'Project Flight: {args.source.stem}')
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    figure_file = args.output / f'{prefix}_acceleration.png'
    fig.savefig(figure_file, dpi=150)
    plt.close(fig)

    print(json.dumps(stats, indent=2))
    print('Saved:', stats_file, 'and', figure_file)
    print('Note: peaks may represent shock or sensor artefacts; they are not body g-loads.')


if __name__ == '__main__':
    main()
