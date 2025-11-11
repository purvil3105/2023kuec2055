import numpy as np
import matplotlib.pyplot as plt

b = [2, 16, 44, 56, 32]     
a = [3, 3, -15, 18, -12]      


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

print("Zeros:", zeros)
print("Poles:", poles)
print("Residues:", residues)

order = np.argsort(np.abs(poles))
sorted_poles = poles[order]
sorted_residues = residues[order]
print("\nPoles sorted by magnitude:", sorted_poles)

ROCs = [
    f"|z| < {np.abs(sorted_poles[0]):.4f}",
    f"{np.abs(sorted_poles[0]):.4f} < |z| < {np.abs(sorted_poles[1]):.4f}",
    f"{np.abs(sorted_poles[1]):.4f} < |z| < {np.abs(sorted_poles[2]):.4f}",
    f"|z| > {np.abs(sorted_poles[-1]):.4f}"
]
print("\nPossible ROCs:")
for i, roc in enumerate(ROCs, 1):
    print(f"ROC {i}: {roc}")

n = np.arange(-10, 15)

h_rocs = []

for i in range(4):
    h = np.zeros_like(n, dtype=complex)
    for Rk, pk in zip(sorted_residues, sorted_poles):
        if i == 0:
            h += -Rk * (pk**n) * (n < 0)
        elif i == 3:
            h += Rk * (pk**n) * (n >= 0)
        else:
            h += Rk * (pk**n)
    h_rocs.append(h)



# titles = [
#     f"ROC1: {ROCs[0]} (Anti-Causal)",
#     f"ROC2: {ROCs[1]} (Two-Sided)",
#     f"ROC3: {ROCs[2]} (Two-Sided)",
#     f"ROC4: {ROCs[3]} (Causal)"
# ]

# plt.figure(figsize=(12, 10))
# for i, h in enumerate(h_rocs):
#     plt.subplot(2, 2, i + 1)
#     plt.stem(n, np.real(h))
#     plt.title(titles[i])
#     plt.xlabel("n")
#     plt.ylabel("h[n] (real part)")
#     plt.grid(True)
# plt.tight_layout()
# plt.show()

# plt.figure(figsize=(6, 6))
# plt.axhline(0, color='black', linewidth=1)
# plt.axvline(0, color='black', linewidth=1)

# Unit circle for reference
uc = plt.Circle((0, 0), 1, color='gray', fill=False, linestyle='dashed')
plt.gca().add_artist(uc)

# Plot zeros and poles
plt.scatter(np.real(zeros), np.imag(zeros), marker='o', s=80, color='blue', label='Zeros')
plt.scatter(np.real(poles), np.imag(poles), marker='x', s=80, color='red', label='Poles')

plt.title('Pole-Zero Plot of G(z)')
plt.xlabel('Real Part')
plt.ylabel('Imaginary Part')
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()
