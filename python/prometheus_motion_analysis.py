"""Prometheus 001B: analyse a phyphox 'Acceleration with g' ZIP export."""
from pathlib import Path
from zipfile import ZipFile

import matplotlib.pyplot as plt
import pandas as pd

archive = Path('Acceleration with g 2026-12-27 14-57-36.zip')
with ZipFile(archive) as z:
    data = pd.read_csv(z.open('Raw Data.csv'))

time = data['Time (s)']
acceleration = data['Absolute acceleration (m/s^2)']
peak_index = acceleration.idxmax()
peak = acceleration.iloc[peak_index]
peak_time = time.iloc[peak_index]

print(f'Recording duration: {time.iloc[-1] - time.iloc[0]:.2f} seconds')
print(f'Samples: {len(data):,}')
print(f'Median acceleration magnitude: {acceleration.median():.2f} m/s²')
print(f'Peak acceleration magnitude: {peak:.2f} m/s² at {peak_time:.2f} seconds')
print(f'Peak / standard gravity: {peak / 9.80665:.2f} g')

plt.figure(figsize=(11, 4.7))
plt.plot(time, acceleration, linewidth=0.8, label='Recorded magnitude')
plt.axhline(9.80665, linestyle='--', linewidth=1, label='Standard gravity (9.80665 m/s²)')
plt.scatter([peak_time], [peak], zorder=5, s=30)
plt.annotate(f'Peak: {peak:.1f} m/s²\nat {peak_time:.2f} s',
             (peak_time, peak), xytext=(-105, -48), textcoords='offset points',
             arrowprops={'arrowstyle': '->'}, fontsize=10)
plt.title('Prometheus 001B | Second iPhone accelerometer recording')
plt.xlabel('Time (s)')
plt.ylabel('Acceleration magnitude (m/s²)')
plt.grid(alpha=0.25)
plt.legend(loc='upper left')
plt.tight_layout()
plt.savefig('prometheus_001B_motion.png', dpi=150)
plt.close()
