# import required library
import numpy as np
import scipy.signal as signal
import matplotlib.pyplot as plt


def mfreqz(b, a, Fs):
  
    wz, hz = signal.freqz(b, a)

    Mag = 20*np.log10(abs(hz))

    Phase = np.unwrap(np.arctan2(np.imag(hz), np.real(hz)))*(180/np.pi)
    
    Freq = wz*Fs/(2*np.pi)
    
    fig = plt.figure(figsize=(10, 6))

    # Plot Magnitude response
    sub1 = plt.subplot(2, 1, 1)
    sub1.plot(Freq, Mag, 'r', linewidth=2)
    sub1.axis([1, Fs/2, -100, 5])
    sub1.set_title('Magnitude Response', fontsize=20)
    sub1.set_xlabel('Frequency [Hz]', fontsize=20)
    sub1.set_ylabel('Magnitude [dB]', fontsize=20)
    sub1.grid()

    # Plot phase angle
    sub2 = plt.subplot(2, 1, 2)
    sub2.plot(Freq, Phase, 'g', linewidth=2)
    sub2.set_ylabel('Phase (degree)', fontsize=20)
    sub2.set_xlabel(r'Frequency (Hz)', fontsize=20)
    sub2.set_title(r'Phase response', fontsize=20)
    sub2.grid()

    plt.subplots_adjust(hspace=0.5)
    fig.tight_layout()
    plt.show()

def impz(b, a):
  
    impulse = np.repeat(0., 60)
    impulse[0] = 1.
    x = np.arange(0, 60)

    response = signal.lfilter(b, a, impulse)

    fig = plt.figure(figsize=(10, 6))
    plt.subplot(211)
    plt.stem(x, response, 'm')
    plt.ylabel('Amplitude', fontsize=15)
    plt.xlabel(r'n (samples)', fontsize=15)
    plt.title(r'Impulse response', fontsize=15)

    plt.subplot(212)
    step = np.cumsum(response) 
    plt.stem(x, step, 'g')
    plt.ylabel('Amplitude', fontsize=15)
    plt.xlabel(r'n (samples)', fontsize=15)
    plt.title(r'Step response', fontsize=15)
    plt.subplots_adjust(hspace=0.5)

    fig.tight_layout()
    plt.show()


Fs = 7000 
fp = np.array([1400, 2100])  
fs = np.array([1050, 2450]) 
Ap = 0.4 
As = 50 


wp = fp/(Fs/2) 
ws = fs/(Fs/2) 

N, wc = signal.cheb1ord(wp, ws, Ap, As)

print('Order of the filter=', N)
print('Cut-off frequency=', wc)

z, p = signal.cheby1(N, Ap, wc, 'bandpass')

print('Numerator Coefficients:', z)
print('Denominator Coefficients:', p)

mfreqz(z, p, Fs)
impz(z, p)