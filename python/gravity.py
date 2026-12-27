import pandas as pd
import matplotlib.pyplot as plt

# PROMETHEUS 001: Analyze real accelerometer data from phyphox.
# Keep this file and acceleration.csv together in your PROMETHEUS folder.
data = pd.read_csv("acceleration.csv")

time = data["Time (s)"]
x = data["Acceleration x (m/s^2)"]
y = data["Acceleration y (m/s^2)"]
z = data["Acceleration z (m/s^2)"]

# Magnitude of the 3D acceleration vector.
magnitude = (x**2 + y**2 + z**2) ** 0.5
mean_acceleration = magnitude.mean()

standard_gravity = 9.80665  # m/s^2: standard reference, not a local measurement
percentage_difference = abs(mean_acceleration - standard_gravity) / standard_gravity * 100

print(f"Samples: {len(data)}")
print(f"Recording duration: {time.iloc[-1] - time.iloc[0]:.2f} s")
print(f"Mean acceleration: {mean_acceleration:.4f} m/s^2")
print(f"Difference from standard gravity: {percentage_difference:.2f}%")

plt.plot(time, magnitude, linewidth=0.8, label="iPhone acceleration")
plt.axhline(standard_gravity, linestyle="--", label="Standard gravity")
plt.axhline(mean_acceleration, linestyle=":", label="Measured mean")
plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration magnitude (m/s^2)")
plt.title("PROMETHEUS 001: Measuring gravity with an iPhone")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("gravity_graph.png", dpi=160)
plt.show()
