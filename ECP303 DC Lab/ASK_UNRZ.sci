clc;
clear;
close;

bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0];

Tb = 1;                  // Bit duration
fc = 5;                  // Carrier frequency
n = 100;                 // Samples per bit
t = 0:Tb/n:Tb*length(bits)-(Tb/n);  // Time vector

// -----------------------------
// Unipolar NRZ Baseband Signal
// -----------------------------
unipolar_nrz = zeros(1, length(t));
for i = 1:length(bits)
    if bits(i) == 1 then
        unipolar_nrz((i-1)*n+1:i*n) = 1;
    else
        unipolar_nrz((i-1)*n+1:i*n) = 0;
    end
end

// -----------------------------
// Carrier Signal
// -----------------------------
carrier = cos(2 * %pi * fc * t);

// -----------------------------
// ASK Modulation
// -----------------------------
ask_signal = unipolar_nrz .* carrier;

// -----------------------------
// ASK Demodulation (Coherent Detection)
// -----------------------------
demodulated = ask_signal .* carrier;   // Multiply by carrier again

// Integration (sum over each bit)
demod_bits = zeros(1, length(bits));
for i = 1:length(bits)
    sample = demodulated((i-1)*n+1:i*n);
    demod_bits(i) = sum(sample);
end

// Threshold decision
threshold = max(demod_bits)/2;
received_bits = (demod_bits > threshold);

// Reconstruct demodulated baseband signal
demodulated_signal = zeros(1, length(t));
for i = 1:length(bits)
    if received_bits(i) == 1 then
        demodulated_signal((i-1)*n+1:i*n) = 1;
    else
        demodulated_signal((i-1)*n+1:i*n) = 0;
    end
end

// -----------------------------
// Plot Results
// -----------------------------
subplot(4,1,1);
plot(t, unipolar_nrz);
xlabel("Time");
ylabel("Amplitude");
title("Unipolar NRZ Baseband Signal");
xgrid();

subplot(4,1,2);
plot(t, carrier);
xlabel("Time");
ylabel("Amplitude");
title("Carrier Signal");
xgrid();

subplot(4,1,3);
plot(t, ask_signal);
xlabel("Time");
ylabel("Amplitude");
title("ASK (Amplitude Shift Keying) Modulated Signal");
xgrid();

subplot(4,1,4);
plot(t, demodulated_signal);
xlabel("Time");
ylabel("Amplitude");
title("Demodulated Signal");
xgrid();

// Display bits
disp("Transmitted bits:");
disp(bits);
disp("Received bits after demodulation:");
disp(received_bits);
