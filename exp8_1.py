import numpy as np
import matplotlib.pyplot as plt

class IIR2Filter(object):

    def cheby1_manual_highpass(self, order, cutoff, rp, fs):

        wc = 2 * fs * np.tan(np.pi * cutoff / fs)  # prewarped cutoff
        eps = np.sqrt(10**(rp/10) - 1)
        mu  = np.arcsinh(1/eps) / order

        # ---------- Step 1: Analog Low-Pass Poles ----------
        poles = []
        for k in range(1, order+1):
            theta = (2*k - 1) * np.pi / (2*order)
            sigma = -np.sinh(mu) * np.sin(theta)
            omega =  np.cosh(mu) * np.cos(theta)
            p = wc * (sigma + 1j * omega)
            poles.append(p)
        poles = np.array(poles)

        # ---------- Step 2: LP → HP Transform ----------
        hp_poles = wc*wc / poles

        # ---------- Step 3: Bilinear Transform ----------
        T = 1/fs
        z_poles = []
        for p in hp_poles:
            z = (2/T + p) / (2/T - p)
            z_poles.append(z)
        z_poles = np.array(z_poles)

        # ---------- Step 4: Convert into Second-Order Sections ----------
        sos_list = []
        poles_sorted = np.sort_complex(z_poles)

        for i in range(0, len(poles_sorted), 2):
            p1 = poles_sorted[i]
            if i+1 < order:
                p2 = poles_sorted[i+1]
            else:
                p2 = np.conj(p1)

            a = np.array([1.0, -(p1 + p2).real, (p1*p2).real])
            b = np.array([1.0, -2.0, 1.0])  # high-pass zero at z = -1

            # normalize gain
            scale = np.abs(np.polyval(b, -1)) / np.abs(np.polyval(a, -1))
            b = b / scale

            sos_list.append(np.hstack([b, a]))

        return np.array(sos_list)

    def createCoeffs(self, order, cutoff, filterType,
                     design='butter', rp=1, rs=1, fs=0):

        self.isThereAnError = 0
        self.COEFFS = []

        if design == 'cheby1' and filterType.lower().startswith("high"):
            self.COEFFS = self.cheby1_manual_highpass(
                order, cutoff[0], rp, fs
            )
        else:
            print("ERROR: Only manual Chebyshev-I HIGH-PASS supported.")
            self.isThereAnError = 1

        return self.COEFFS

    def __init__(self, order, cutoff, filterType,
                 design='cheby1', rp=1, rs=1, fs=0):

        self.COEFFS = self.createCoeffs(order, cutoff,
                                        filterType, design,
                                        rp, rs, fs)

        self.buffer1 = np.zeros(len(self.COEFFS))
        self.buffer2 = np.zeros(len(self.COEFFS))

    def filter(self, x):

        if len(self.COEFFS) == 0:
            return x

        inp = x

        for i in range(len(self.COEFFS)):
            b = self.COEFFS[i][0:3]
            a = self.COEFFS[i][3:6]

            # Direct Form II Transposed
            acc = inp - a[1]*self.buffer1[i] - a[2]*self.buffer2[i]
            out = b[0]*acc + b[1]*self.buffer1[i] + b[2]*self.buffer2[i]

            self.buffer2[i] = self.buffer1[i]
            self.buffer1[i] = acc
            inp = out

        return out

    def freq_response(self, fs, n_points=2048):
        w = np.linspace(0, np.pi, n_points)
        z = np.exp(1j * w)

        H = np.ones_like(z, dtype=complex)

        for sec in self.COEFFS:
            b = sec[0:3]
            a = sec[3:6]

            num = b[0] + b[1]*z**(-1) + b[2]*z**(-2)
            den = a[0] + a[1]*z**(-1) + a[2]*z**(-2)

            H *= num / den

        f = w * fs / (2*np.pi)
        return f, H

if __name__ == "__main__":

    fs = 1000
    t = np.linspace(0, 1, fs)

    sig = np.sin(2*np.pi*20*t) + np.sin(2*np.pi*300*t)

    HPF = IIR2Filter(
        order=6,
        cutoff=[150],
        filterType="highpass",
        design="cheby1",
        rp=1,
        fs=fs
    )

    y = np.array([HPF.filter(s) for s in sig])

    plt.figure(figsize=(10,4))
    plt.plot(t, sig, label="Input")
    plt.plot(t, y, label="Filtered (High-Pass)")
    plt.legend()
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.title("Manual Chebyshev-I High-Pass Filter Output")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    f, H = HPF.freq_response(fs)

    plt.figure(figsize=(10,4))
    plt.plot(f, 20*np.log10(np.abs(H)))
    plt.title("Frequency Response (Manual Chebyshev-I HPF)")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
