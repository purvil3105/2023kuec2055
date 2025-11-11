import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(64)
N = len(x)
omega = 2 * np.pi / N

X = [0] * N
for m in range(N):
    temp = 0
    for n in range(N):
        temp += x[n] * np.exp(-1j * omega * m * n)
    X[m] = temp

x_reconstructed = [0] * N
for n in range(N):
    temp = 0
    for k in range(N):
        temp += X[k] * np.exp(1j * omega * n * k)
    x_reconstructed[n] = (1 / N) * temp

print("Original signal:     ", np.round(x[:10], 5))
print("Reconstructed signal:", np.round(x_reconstructed[:10], 5))

# plt.figure(figsize=(12, 5))

plt.subplot(1, 3, 1)
plt.stem(range(N), x)
plt.title("x[n]")
plt.xlabel("Sample Index")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(1, 3, 2)
plt.stem(range(N), X)
plt.title("X[k]")
plt.xlabel("Sample Index")
plt.ylabel("amplitude")
plt.grid(True)

plt.subplot(1, 3, 3)
plt.stem(range(N), x_reconstructed)
plt.title("x[n]")
plt.xlabel("Sample Index")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()
