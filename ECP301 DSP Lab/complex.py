# represent complex exponential in form of real and imaginary part and plot both
import numpy as np
import matplotlib.pyplot as plt

omega = 2 * np.pi
fs = 100
ts = 1/fs
n = np.linspace(-0.5, 0.5, fs)
a = 2
f = 100
x = a * np.exp(1j * omega * n)
real = a*np.cos(omega * f/fs *n)
img = a*np.sin(omega * f/fs *n)


plt.subplot(2, 1, 1)
plt.stem(n, real)
plt.title('Real Part')
plt.ylabel('Amplitude')
plt.grid(True)

# Imaginary Part
plt.subplot(2, 1, 2)
plt.stem(n, img)
plt.title('Imaginary Part')
plt.xlabel('Time (t)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.tight_layout()
plt.show()

