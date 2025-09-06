
# Main demonstration script per LHC brief
import numpy as np
import matplotlib.pyplot as plt
from signal_ICT_JenishDesai_92510133025 import (
    unit_step, unit_impulse, ramp_signal,
    sine_wave, cosine_wave, exponential_signal,
    time_shift, time_scale, signal_addition, signal_multiplication
)

# 1) Generate and plot a unit step and unit impulse of length 20
n = np.arange(-10, 10)  # length 20
step = unit_step(n)
impulse = unit_impulse(n)

# 2) Generate a sine wave (A=2, f=5 Hz, phase 0) over t in [0, 1] sec
t = np.linspace(0.0, 1.0, 500, endpoint=False)
sine = sine_wave(2.0, 5.0, 0.0, t)

# 3) Time shift sine wave by +5 samples (delay) and plot both
shifted = time_shift(sine, 5)
plt.plot(t, sine, label="Original Sine")
plt.plot(t, shifted, label="Shifted by +5 samples")
plt.title("Time Shift Operation")
plt.xlabel("t (seconds)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.show()

# 4) Addition of unit step and ramp signal and plot
ramp = ramp_signal(n)
added = signal_addition(step, ramp)
plt.stem(n, added)
plt.title("Addition: Unit Step + Ramp")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

# 5) Multiply a sine and cosine (same frequency) and plot
cosine = cosine_wave(2.0, 5.0, 0.0, t)
multiplied = signal_multiplication(sine, cosine)
plt.plot(t, multiplied)
plt.title("Point-wise Multiplication: Sine * Cosine (f=5 Hz)")
plt.xlabel("t (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()
