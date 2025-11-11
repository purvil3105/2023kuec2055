# compute z-tranform from the given tranfer function and its ROC using MATLAB. Compute rational z-tranform from the given poles and zeros using MATLAB

import numpy as np
import matplotlib.pyplot as plt

def z_transform(h, z):
    H = 0
    for n in range(len(h)):
        H += h[n] * (z ** (-n))
    return H

h = [1,2,3,4,5,6,7,8,9,10]
n = len(h)

z_mag = np.linspace(0.1, 2, 100)
H_vals = []

for z in z_mag:
    H_vals.append(abs(z_transform(h, z)))

print("Z-transform H(z) = ", end="")
for i in range(n):
    term = f"{h[i]}z^-{i}"
    if i < n-1:
        print(term + " + ", end="")
    else:
        print(term)


plt.plot(z_mag, H_vals)
plt.title("Magnitude of H(z) vs |z|")
plt.xlabel("|z|")
plt.ylabel("|H(z)|")
plt.grid(True)
plt.show()

theta = np.linspace(0, 2*np.pi, 400)
unit_circle = np.exp(1j * theta)

plt.figure(figsize=(6,6))
plt.plot(np.real(unit_circle), np.imag(unit_circle), 'b-', label='Unit Circle')
plt.fill(np.real(unit_circle)*5, np.imag(unit_circle)*5, color='lightgray', alpha=0.3, label='ROC: |z|>0')
plt.title("Region of Convergence (ROC) for Finite-Length Causal Sequence")
plt.xlabel("Re{z}")
plt.ylabel("Im{z}")
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()
