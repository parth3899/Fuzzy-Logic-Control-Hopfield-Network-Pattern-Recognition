import numpy as np
import matplotlib.pyplot as plt

# Define altitude range
h = np.linspace(0, 1500, 100)

# Initialize membership arrays
NZ_membership = np.zeros_like(h)
LA_membership = np.zeros_like(h)
MA_membership = np.zeros_like(h)
HA_membership = np.zeros_like(h)

# Calculate Near-Zero (NZ) membership
for i in range(len(h)):
    if h[i] <= 100:
        NZ_membership[i] = 1
    elif 100 < h[i] <= 300:
        NZ_membership[i] = (300 - h[i]) / 200
    else:
        NZ_membership[i] = 0

# Calculate Low Altitude (LA) membership
for i in range(len(h)):
    if 100 < h[i] <= 350:
        LA_membership[i] = (h[i] - 100) / 250
    elif 350 < h[i] <= 600:
        LA_membership[i] = (600 - h[i]) / 250
    else:
        LA_membership[i] = 0

# Calculate Medium Altitude (MA) membership
for i in range(len(h)):
    if 400 < h[i] <= 750:
        MA_membership[i] = (h[i] - 400) / 350
    elif 750 < h[i] <= 1100:
        MA_membership[i] = (1100 - h[i]) / 350
    else:
        MA_membership[i] = 0

# Calculate High Altitude (HA) membership
for i in range(len(h)):
    if 1000 < h[i] <= 1300:
        HA_membership[i] = (h[i] - 1000) / 300
    elif h[i] > 1300:
        HA_membership[i] = 1
    else:
        HA_membership[i] = 0

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(h, NZ_membership, label="Near-Zero (NZ)", color='blue')
plt.plot(h, LA_membership, label="Low Altitude (LA)", color='green')
plt.plot(h, MA_membership, label="Medium Altitude (MA)", color='black')
plt.plot(h, HA_membership, label="High Altitude (HA)", color='red')

plt.title("Membership Functions for Altitude h(t)")
plt.xlabel("Altitude h(t) [ft]")
plt.ylabel("Membership Value")
plt.legend(loc="upper right")
plt.grid(True)
plt.ylim(-0.1, 1.1)
plt.xlim(0, 1500)
plt.tight_layout()
plt.show()
