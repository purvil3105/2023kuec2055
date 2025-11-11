import numpy as np
import matplotlib.pyplot as plt


N = 20
n = np.arange(N)
h = 2 ** n 

def z_transform(h, z):
    H = 0
    for n in range(len(h)):
        H += h[n] * (z ** (-n))
    return H

z_mag = np.linspace(0.1, 5, 400)
H_vals = []

for z in z_mag:
    H_vals.append(abs(z_transform(h, z)))

print("Z-transform (approx for N samples): H(z) = ", end="")
for i in range(len(h)):
    term = f"{h[i]}z^-{i}"
    if i < len(h)-1:
        print(term + " + ", end="")
    else:
        print(term)

plt.figure()
plt.plot(z_mag, H_vals, 'b')
plt.title("|H(z)| vs |z| for h[n] = 2^n u[n]")
plt.xlabel("|z|")
plt.ylabel("|H(z)|")
plt.grid(True)
plt.show()


theta = np.linspace(0, 2*np.pi, 400)
a = 2 

outer_circle = a * np.exp(1j * theta)
unit_circle = np.exp(1j * theta)

plt.figure(figsize=(6,6))
plt.plot(np.real(unit_circle), np.imag(unit_circle), 'b-', label='Unit Circle')
plt.plot(np.real(outer_circle), np.imag(outer_circle), 'r--', label='|z|=2 (ROC boundary)')

plt.fill(np.real(outer_circle)*2, np.imag(outer_circle)*2, color='lightgray', alpha=0.3, label='ROC: |z|>2')

plt.title("Region of Convergence (ROC) for h[n] = 2^n u[n]")
plt.xlabel("Re{z}")
plt.ylabel("Im{z}")
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()
