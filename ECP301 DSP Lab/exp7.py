import numpy as np
import matplotlib.pyplot as plt

def partial_fraction_expansion(b, a):
    poles = np.roots(a)
    zeros = np.roots(b)

    da = np.polyder(a)
    residues = []
    for pk in poles:
        B_pk = np.polyval(b, pk)
        dA_pk = np.polyval(da, pk)
        Rk = B_pk / dA_pk
        residues.append(Rk)

    return np.array(residues), np.array(poles), np.array(zeros)


def plot_pole_zero(zeros, poles):
  
    plt.figure(figsize=(6,6))
    plt.axhline(0, color='black')
    plt.axvline(0, color='black')

    uc = plt.Circle((0,0), 1, color='gray', fill=False, linestyle='dashed')
    plt.gca().add_artist(uc)

    plt.scatter(np.real(zeros), np.imag(zeros), marker='o', color='blue', label='Zeros')
    plt.scatter(np.real(poles), np.imag(poles), marker='x', color='red', label='Poles')

    plt.title('Pole-Zero Plot in z-plane')
    plt.xlabel('Real Part')
    plt.ylabel('Imaginary Part')
    plt.grid(True)
    plt.axis('equal')
    plt.legend()
    plt.show()


def plot_frequency_response(b, a):
    w = np.linspace(0, np.pi, 512)
    ejw = np.exp(1j * w)
    H = np.polyval(b, ejw**-1) / np.polyval(a, ejw**-1)
    plt.figure()
    plt.plot(w/np.pi, 20*np.log10(np.abs(H)))
    plt.title('Magnitude Response |H(e^{jω})| (dB)')
    plt.xlabel('Normalized Frequency (×π rad/sample)')
    plt.ylabel('Magnitude (dB)')
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    b = [2, 16, 44, 56,32]
    a = [3, 3, -15, 18, -12]

    residues, poles, zeros = partial_fraction_expansion(b, a)
    print("Residues (R_k):", residues)
    print("Poles (p_k):", poles)
    print("Zeros (z_k):", zeros)

    plot_pole_zero(zeros, poles)
    plot_frequency_response(b, a)
