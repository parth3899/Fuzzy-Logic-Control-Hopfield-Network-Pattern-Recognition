import numpy as np
import matplotlib.pyplot as plt

# Parameters for force
f = np.linspace(-50, 50, 1000)

# Define fuzzy sets
DLF = np.maximum(np.minimum((f + 50) / 20, (-10 - f) / 20), 0)
DSF = np.maximum(np.minimum((f + 30) / 15, (0   - f) / 15), 0)
ZF  = np.maximum(np.minimum((f + 10) / 10, (10  - f) / 10), 0)
USF = np.maximum(np.minimum((f - 0)  / 15, (30  - f) / 15), 0)
ULF = np.maximum(np.minimum((f - 10) / 20, (50  - f) / 20), 0)

# Plot the fuzzy sets
plt.figure(figsize=(10, 6))
plt.plot(f, DLF, label='DLF (Down Large Force)', color='red')
plt.plot(f, DSF, label='DSF (Down Small Force)', color='orange')
plt.plot(f, ZF,  label='ZF (Zero Force)',        color='green')
plt.plot(f, USF, label='USF (Up Small Force)',   color='blue')
plt.plot(f, ULF, label='ULF (Up Large Force)',   color='yellow')

plt.title('Fuzzy Sets for Control Force f(t)')
plt.xlabel('Force (lb·sec)')
plt.ylabel('Membership Values')
plt.legend(loc='upper left')
plt.grid(True)
plt.tight_layout()
plt.show()
