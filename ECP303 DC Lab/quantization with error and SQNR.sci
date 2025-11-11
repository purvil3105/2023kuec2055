f = 5;
Fs = 1000;
T = 1;
n_bits = 4;

N = T * Fs;
t = linspace(0, T, N);
x = cos(2 * %pi * f * t);


noise_power = 0.05;
noise = sqrt(noise_power) * rand(1, N, "normal");
x_noisy = x + noise;


L = 2^n_bits;
x_min = min(x_noisy);
x_max = max(x_noisy);
delta = (x_max - x_min) / L;

xq = round((x_noisy - x_min) / delta) * delta + x_min;


signal_power = mean(x_noisy.^2);
quantization_error = x_noisy - xq;
noise_power_quant = mean(quantization_error.^2);
SQNR = 10 * log10(signal_power / noise_power_quant);



disp("Signal-to-Quantization-Noise Ratio (SQNR) = " + string(format(SQNR, '%.2f')) + " dB");

clf();

subplot(3,1,1);
plot(t, x);
xtitle("Original COS Wave");
xlabel("Time (s)");
ylabel("Amplitude");

subplot(3,1,2);
plot(t, x_noisy);
xtitle("Noisy COS Wave (Noise power = " + string(noise_power) + ")");
xlabel("Time (s)");
ylabel("Amplitude");

subplot(3,1,3);
plot(t, xq, 'r');
xtitle("Quantized Noisy COS Wave (" + string(n_bits) + " bits) - SQNR = " + string(format(SQNR, '%.2f')) + " dB");
xlabel("Time (s)");
ylabel("Amplitude");
