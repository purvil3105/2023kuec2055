import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz

# --- System coefficients ---
b = [2, 16, 44, 56, 32]
a = [3, 3, -15, 18, -12]

# --- Partial Fraction Expansion ---
def partial_fraction_expansion(b, a):
    poles = np.roots(a)
    zeros = np.roots(b)
    da = np.polyder(a)
    residues = []
    for pk in poles:
        Rk = np.polyval(b, pk) / np.polyval(da, pk)
        residues.append(Rk)
    return np.array(residues), np.array(poles), np.array(zeros)

residues, poles, zeros = partial_fraction_expansion(b, a)

# --- Sort poles and unique magnitudes ---
order = np.argsort(np.abs(poles))
sorted_poles = poles[order]
sorted_residues = residues[order]
unique_mags = np.unique(np.round(np.abs(sorted_poles), 4))

# --- Build ROCs (store magnitudes separately for easier computation) ---
ROC_mags = [0] + list(unique_mags) + [np.inf]  # include 0 and infinity for boundaries
ROC_labels = [
    f"|z| < {unique_mags[0]:.4f}",  # anti-causal
    *[f"{unique_mags[i]:.4f} < |z| < {unique_mags[i+1]:.4f}" for i in range(len(unique_mags)-1)],
    f"|z| > {unique_mags[-1]:.4f}"  # causal
]

print("\nPoles sorted by magnitude:", sorted_poles)
print("Unique pole magnitudes:", unique_mags)
print("\nPossible ROCs:")
for i, label in enumerate(ROC_labels, 1):
    print(f"ROC {i}: {label}")

# --- Define n range ---
n = np.arange(-20, 30)

# --- Compute impulse responses for each ROC ---
h_rocs = []

for i in range(len(ROC_labels)):
    h = np.zeros_like(n, dtype=complex)
    r_min = ROC_mags[i]      # inner boundary
    r_max = ROC_mags[i+1]    # outer boundary
    for Rk, pk in zip(sorted_residues, sorted_poles):
        mag = np.abs(pk)
        # Determine if pole is inside ROC radius
        if mag < r_max and mag > r_min:
            # Two-sided pole? We can split based on n
            h += Rk * (pk**n)
        elif mag <= r_min:
            # Anti-causal (left-sided)
            h += -Rk * (pk**n) * (n < 0)
        else:  
            # Causal (right-sided)
            h += Rk * (pk**n) * (n >= 0)
    h_rocs.append(h)

# --- Plot impulse responses ---
plt.figure(figsize=(12, 10))
for i, h in enumerate(h_rocs):
    plt.subplot(2, 2, i+1)
    plt.stem(n, np.real(h))
    plt.title(f"ROC{i+1}: {ROC_labels[i]}")
    plt.xlabel('n')
    plt.ylabel('h[n] (real part)')
    plt.grid(True)
plt.tight_layout()
plt.show()
