# Fuzzy Logic Control & Hopfield Network Pattern Recognition

**Author:** Parth Dineshbhai Pandya  
**Institution:** Tennessee State University — College of Engineering  
**Course:** CISE 5110 — Intelligent Systems and Machine Learning  
**Instructor:** Dr. Zein Sabatto  
**Semester:** Spring 2025

---

## Abstract

This project presents the implementation of a Hopfield feedback memory network for pattern recognition — specifically, storing and retrieving binary images of letters A through E. The system is designed to recover accurate patterns even in the presence of pixel-level damage.

Binary images of size **12×10 pixels** were generated for each letter in MATLAB. A weight matrix was computed to store the patterns, and the network was tested against **20% and 30% random pixel corruption**. The project also implements **Fuzzy Logic membership functions** for altitude, velocity, and force control variables.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Theory](#theory)
- [Fuzzy Logic Implementation](#fuzzy-logic-implementation)
- [Hopfield Network Implementation](#hopfield-network-implementation)
- [Results](#results)
- [Conclusion](#conclusion)
- [Repository Structure](#repository-structure)
- [Requirements](#requirements)
- [Usage](#usage)
- [References](#references)

---

## Project Overview

This project has two main components:

| Component | Description |
|-----------|-------------|
| **Hopfield Memory Network** | Store and retrieve 12×10 binary images of letters A–E under noise |
| **Fuzzy Logic Controller** | Define membership functions for altitude (h), velocity (v), and force (f) |

---

## Theory

### Associative Memory

Associative memory allows a system to recover previously stored patterns from incomplete or corrupted inputs — mimicking aspects of human memory. A Hopfield network implements this via **energy-minimizing dynamics**.

Patterns are stored as stable states. Retrieval uses the **Hebbian learning rule** with bipolar (-1/+1) encoding. The weight matrix is computed as:

```
Wij = Σ (2*aim - 1)(2*bjm - 1)   for m = 1 to M patterns
```

### Hebbian Learning & Pattern Retrieval

Each neuron updates its state iteratively based on a weighted sum of inputs:

```
net_i(t+1) = Σ Wij * Xj(t) + θi
X_i(t+1)   = φ(net_i(t+1))
```

Iterations continue until the network reaches a stable state corresponding to the nearest stored pattern.

### Hopfield Network Properties

- **Noise resilience** — can flip states even when inputs are corrupted
- **Associative recall** — retrieves full patterns from partial cues
- **Energy minimization** — guaranteed to converge to a stable state
- **Capacity** — can store up to ~0.138N patterns for N neurons reliably

---

## Fuzzy Logic Implementation

### Altitude Membership Functions `h(t)` — Range: 0 to 1500 ft

| Fuzzy Set | Type | Range (ft) |
|-----------|------|------------|
| Near Zero (NZ) | Trapezoidal | 0 – 300 |
| Low Altitude (LA) | Triangular | 100 – 600 |
| Medium Altitude (MA) | Triangular | 400 – 1100 |
| High Altitude (HA) | Trapezoidal | 1000 – 1500 |

### Velocity Membership Functions `v(t)` — Range: -40 to +40 ft/sec

| Fuzzy Set | Type | Range (ft/sec) |
|-----------|------|----------------|
| Down Large Velocity (DLV) | Trapezoidal | [-40, -15] |
| Down Small Velocity (DSV) | Trapezoidal | [-30, 0] |
| Zero Velocity (ZV) | Triangular | [-5, 5] |
| Up Small Velocity (USV) | Triangular | [0, 20] |
| Up Large Velocity (ULV) | Trapezoidal | [20, 40] |

### Force Membership Functions `f(t)` — Range: -50 to +50 lb·sec

| Fuzzy Set | Type | Range (lb·sec) |
|-----------|------|----------------|
| Down Large Force (DLF) | Triangular | [-50, -10] |
| Down Small Force (DSF) | Triangular | [-30, 0] |
| Zero Force (ZF) | Triangular | [-10, 10] |
| Up Small Force (USF) | Triangular | [0, 30] |
| Up Large Force (ULF) | Triangular | [10, 50] |

---

## Hopfield Network Implementation

### Setup

- **Image size:** 12 × 10 pixels (120 neurons)
- **Patterns stored:** 5 binary images — letters A, B, C, D, E
- **Encoding:** Bipolar (-1 / +1)
- **Weight matrix:** Computed via outer product Hebbian rule
- **Corruption levels tested:** 20% and 30% random pixel flip
- **Tool:** MATLAB

### Algorithm

```
1. Define 12×10 binary images for letters A through E
2. Convert to bipolar encoding: 0 → -1, 1 → +1
3. Compute weight matrix W using Hebbian learning:
      W = Σ (p * p^T) for each pattern p, with diagonal = 0
4. Corrupt test images by randomly flipping 20% / 30% of pixels
5. Feed corrupted image into network
6. Iteratively update neuron states until convergence:
      X(t+1) = sign(W * X(t))
7. Compare recovered pattern to original stored pattern
```

---

## Results

### Hopfield Network — Pattern Recovery

The network was trained on letters A–E and tested with both 20% and 30% pixel corruption levels.

#### 20% Pixel Corruption Results

| Letter | Corrupted | Recovered | Success |
|--------|-----------|-----------|---------|
| A | 20% pixels flipped | Original restored | ✅ |
| B | 20% pixels flipped | Original restored | ✅ |
| C | 20% pixels flipped | Original restored | ✅ |
| D | 20% pixels flipped | Original restored | ✅ |
| E | 20% pixels flipped | Original restored | ✅ |

> ✅ **All 5 letters successfully recovered** after 3 iterations with 20% corruption.

#### 30% Pixel Corruption Results

| Letter | Corrupted | Recovered | Success |
|--------|-----------|-----------|---------|
| A | 30% pixels flipped | Original restored | ✅ |
| B | 30% pixels flipped | Original restored | ✅ |
| C | 30% pixels flipped | Original restored | ✅ |
| D | 30% pixels flipped | Original restored | ✅ |
| E | 30% pixels flipped | Original restored | ✅ |

> ✅ **All 5 letters successfully recovered** at 30% corruption — with a slight delay in convergence compared to 20%.

#### Key Findings

| Metric | 20% Corruption | 30% Corruption |
|--------|---------------|----------------|
| Letters recovered | 5 / 5 | 5 / 5 |
| Iterations to converge | ~3 | ~3 (delayed) |
| Noise reduction | Significant | Significant |
| Pattern accuracy | Full restoration | Full restoration |

### Fuzzy Logic — Membership Function Plots

The Python scripts produce three membership function plots:

| Plot | Variable | Output |
|------|----------|--------|
| **Fig. 1** | Altitude h(t) | NZ, LA, MA, HA curves over [0, 1500] ft |
| **Fig. 2** | Velocity v(t) | DLV, DSV, ZV, USV, ULV curves over [-40, 40] ft/sec |
| **Fig. 3** | Force f(t) | DLF, DSF, ZF, USF, ULF curves over [-50, 50] lb·sec |

---

## Conclusion

- **Hopfield networks demonstrate strong noise tolerance** — all patterns (A–E) were successfully restored at both 20% and 30% pixel corruption levels.
- **Convergence speed:** The network required approximately **3 iterations** per letter to restore corrupted images.
- **30% corruption** introduced a slight delay compared to 20%, but full pattern recovery was still achieved.
- **Error tolerance:** Despite significant corruption, the network's energy-minimizing dynamics reliably converged to the correct stored state.
- **Fuzzy Logic** membership functions were correctly defined and plotted for altitude, velocity, and force — providing a foundation for fuzzy inference-based control.
- **Limitation:** Storing too many patterns relative to network size can lead to spurious states. For 120 neurons, reliable capacity is approximately 16 patterns.

---

## Repository Structure

```
hopfield-fuzzy-logic/
├── fuzzy_altitude.py          # Membership functions for altitude h(t)
├── fuzzy_velocity.py          # Membership functions for velocity v(t)
├── fuzzy_force.py             # Membership functions for force f(t)
├── hopfield_network.m         # MATLAB: Hopfield network (store & retrieve A–E)
└── README.md                  # Project documentation
```

---

## Requirements

### Python (Fuzzy Logic)

- Python 3.8+
- NumPy
- Matplotlib

```bash
pip install numpy matplotlib
```

### MATLAB (Hopfield Network)

- MATLAB R2020a or later
- No additional toolboxes required

---

## Usage

### Fuzzy Logic (Python)

```bash
# Altitude membership functions
python fuzzy_altitude.py

# Velocity membership functions
python fuzzy_velocity.py

# Force membership functions
python fuzzy_force.py
```

### Hopfield Network (MATLAB)

```matlab
% Run in MATLAB command window
hopfield_network
```

The script will:
1. Generate 12×10 binary images for letters A–E
2. Train the network and compute the weight matrix W
3. Apply 20% and 30% pixel corruption
4. Display original, corrupted, and recovered images side by side

---

## References

1. E. W. M. et al., "Energy Minimization in the Convergence of Hopfield Networks," IEEE.
2. L. M. Ionescu, "VLSI Implementation of an Associative Memory," 2018.
3. IEEE International Joint Conference on Neural Networks, Hong Kong, China, August 2009. Available: https://ieeexplore.ieee.org/document/5276147
4. "The Asymmetric Hopfield Model," *International Joint Conference on Neural Networks*, 1995.
5. A. P. Engelbrecht, *Computational Intelligence: An Introduction*, Wiley, 2007.