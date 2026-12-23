import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erf


t = np.linspace(0, 6, 6000)

t_beat= 60/60
t_local = t % t_beat

# Physiologically realistic amplitudes(mV) timings(s) and widths (s)

P = 0.15 * np.exp(-((t_local - 0.30) ** 2) / (2 * 0.025 ** 2))
Q = -0.08 * np.exp(-((t_local - 0.46) ** 2) / (2 * 0.008 ** 2))
R = 1.20 * np.exp(-((t_local - 0.50) ** 2) / (2 * 0.010 ** 2))
S = -0.25 * np.exp(-((t_local - 0.54) ** 2) / (2 * 0.010 ** 2))

T = 0.28 * np.exp(-((t_local - 0.72) ** 2) / (2 * 0.040 ** 2)) * (1 + erf(-2 * (t_local - 0.72) / (1.414 * 0.040)))




ECG = P + Q + R + S + T

plt.plot(t, ECG, color="black", label="Normal Sinus Rhythm (60 BPM)")
plt.xlabel("Time (seconds)")
plt.ylabel("Voltage (mV)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.show()
