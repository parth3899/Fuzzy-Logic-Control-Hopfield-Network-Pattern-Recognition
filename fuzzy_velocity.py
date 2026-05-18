import numpy as np
import matplotlib.pyplot as plt

# Range of velocity values
velocities = np.linspace(-40, 40, 600)

# Initialize membership values
DLV_vals = []
DSV_vals = []
ZV_vals  = []
USV_vals = []
ULV_vals = []

for v in velocities:
    # DLV: Down Large Velocity
    if v <= -40:
        DLV = 0
    elif -40 < v <= -30:
        DLV = (v + 40) / 10
    elif -30 < v <= -20:
        DLV = 1
    elif -20 < v <= -15:
        DLV = (-15 - v) / 5
    else:
        DLV = 0
    DLV_vals.append(DLV)

    # DSV: Down Small Velocity
    if -30 < v <= -20:
        DSV = (v + 30) / 10
    elif -20 < v <= -10:
        DSV = 1
    elif -10 < v <= 0:
        DSV = (0 - v) / 10
    else:
        DSV = 0
    DSV_vals.append(DSV)

    # ZV: Zero Velocity
    if -5 <= v <= 0:
        ZV = (v + 5) / 5
    elif 0 < v <= 5:
        ZV = (5 - v) / 5
    else:
        ZV = 0
    ZV_vals.append(ZV)

    # USV: Up Small Velocity
    if 0 <= v <= 10:
        USV = v / 10
    elif 10 < v <= 20:
        USV = (20 - v) / 10
    else:
        USV = 0
    USV_vals.append(USV)

    # ULV: Up Large Velocity
    if 20 <= v <= 30:
        ULV = (v - 20) / 10
    elif 30 < v <= 40:
        ULV = 1
    elif 40 < v <= 45:
        ULV = (45 - v) / 5
    else:
        ULV = 0
    ULV_vals.append(ULV)

# Plot the membership functions
plt.figure(figsize=(10, 6))
plt.plot(velocities, DLV_vals, label="DLV (Down Large Velocity)", color='orange')
plt.plot(velocities, DSV_vals, label="DSV (Down Small Velocity)", color='black')
plt.plot(velocities, ZV_vals,  label="ZV (Zero Velocity)",        color='yellow')
plt.plot(velocities, USV_vals, label="USV (Up Small Velocity)",   color='blue')
plt.plot(velocities, ULV_vals, label="ULV (Up Large Velocity)",   color='red')

plt.title("Fuzzy Membership Functions for Velocity v(t)")
plt.xlabel("Velocity (ft/sec)")
plt.ylabel("Membership Values")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
