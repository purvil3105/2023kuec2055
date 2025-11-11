
f = 5;                      
Fs = 1000;                  
T = 1;                     
n_bits = 4;               


N = T * Fs;               
t = linspace(0, T, N);     
x = cos(2 * %pi * f * t);   


L = 2^n_bits;            
x_min = min(x);
x_max = max(x);
delta = (x_max - x_min) / (L);  
xq = round((x) / delta) * delta + x_min; 


clf();
subplot(2, 1, 1);
plot(t, x);
title("Original COS Wave");
xlabel("Time (s)");
ylabel("Amplitude");

subplot(2, 1, 2);
plot(t, xq, 'r');
title("Quantized COS Wave (" + string(n_bits) + " bits)");
xlabel("Time (s)");
ylabel("Amplitude");

