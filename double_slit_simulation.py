import numpy as np
import matplotlib.pyplot as plt

# Parameters
lambda_photon = 5e-7  # Wavelength (m)
d = 1e-4  # Distance between slits (m)
D = 1.0  # Distance from slits to screen (m)
c = 3e8  # Speed of light (m/s)
alpha = 1.5  # Speed factor for OUT waves (v_OUT = alpha * c)
nu = c / lambda_photon  # Frequency (Hz)
omega = 2 * np.pi * nu  # Angular frequency (rad/s)
k = 2 * np.pi / lambda_photon  # Wave number (1/m)
R = 0.1  # Effective reflection distance for IN waves (m, arbitrary)

# Screen coordinates
y = np.linspace(-0.01, 0.01, 1000)  # Position y on the screen (m)
x_screen = D  # Screen position x (m)

# Slit positions
x_f1 = np.array([0, -d/2, 0])  # Slit 1
x_f2 = np.array([0, d/2, 0])   # Slit 2

# Calculate distances r1 and r2 (slits to screen points)
r1 = np.sqrt((x_screen - x_f1[0])**2 + (y - x_f1[1])**2)  # Distance from slit 1 to screen point
r2 = np.sqrt((x_screen - x_f2[0])**2 + (y - x_f2[1])**2)  # Distance from slit 2 to screen point

# Paraxial approximation for simplification
r1_approx = D + (y + d/2)**2 / (2 * D)
r2_approx = D + (y - d/2)**2 / (2 * D)

# Amplitudes of OUT and IN waves
A = 1.0  # Amplitude of OUT waves
B = 0.5  # Amplitude of IN waves (arbitrary, < A for partial reflection)
t = 0  # Arbitrary time (stationary pattern)

# OUT and IN waves from each slit
u_out1 = A / r1_approx * np.cos(omega * t - k * r1_approx / alpha)
u_out2 = A / r2_approx * np.cos(omega * t - k * r2_approx / alpha)
u_in1 = B / r1_approx * np.cos(omega * t - k * (r1_approx + 2*R) / alpha)
u_in2 = B / r2_approx * np.cos(omega * t - k * (r2_approx + 2*R) / alpha)

# Total amplitude
u_total = u_out1 + u_out2 + u_in1 + u_in2

# Intensity
intensity = u_total**2

# Normalize for visualization
intensity = intensity / np.max(intensity)

# Plot the interference pattern
plt.figure(figsize=(10, 6))
plt.plot(y * 1000, intensity, label="Interference Pattern")
plt.xlabel("Position y on the screen (mm)")
plt.ylabel("Normalized Intensity")
plt.title("Simulation of Young’s Double-Slit Interference Pattern (IN/OUT Paradigm)")
plt.grid(True)
plt.legend()
plt.show()

# Calculate fringe separation
delta_y = alpha * lambda_photon * D / d
print(f"Fringe separation: {delta_y * 1000:.3f} mm")