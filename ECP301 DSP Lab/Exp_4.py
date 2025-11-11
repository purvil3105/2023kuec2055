import math
import cmath
import matplotlib.pyplot as plt

def DFT(x):
    N = len(x)
    X = []
    for k in range(N):
        sum_val = 0
        for n in range(N):
            angle = -2j * math.pi * k * n / N
            sum_val += x[n] * cmath.exp(angle)
        X.append(sum_val)
    return X

def IDFT(X):
    N = len(X)
    x = []
    for n in range(N):
        sum_val = 0
        for k in range(N):
            angle = 2j * math.pi * k * n / N
            sum_val += X[k] * cmath.exp(angle)
        x.append(sum_val / N)
    return x

x = [1, 2, 3, 4]

X = DFT(x)
x_reconstructed = IDFT(X)

X_magnitude = [abs(val) for val in X]
x_reconstructed_real = [val.real for val in x_reconstructed]

plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.stem(range(len(x)), x, linefmt='b-', markerfmt='bo', basefmt='r-', label='Original')
plt.stem(range(len(x_reconstructed_real)), x_reconstructed_real, linefmt='g--', markerfmt='go', basefmt='r-', label='Reconstructed (IDFT)')
plt.title("Original vs Reconstructed Sequence")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.stem(range(len(X_magnitude)), X_magnitude)  # Removed use_line_collection
plt.title("Magnitude of DFT Coefficients")
plt.xlabel("k")
plt.ylabel("|X[k]|")
plt.grid(True)

plt.tight_layout()
plt.show()
