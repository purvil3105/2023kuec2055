// Binary FSK Modulation in Scilab

clc;
clear;
close;


bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0];


Tb = 1;                  
n = 100;                  
t = 0:Tb/n:Tb*length(bits)-(Tb/n); 

f1 = 5;   // Frequency for bit 1 (Hz)
f2 = 2;   // Frequency for bit 0 (Hz)


fsk_signal = zeros(1, length(t));
baseband = zeros(1, length(t));

for i = 1:length(bits)
    if bits(i) == 1 then
        // Bit 1: use frequency f1
        fsk_signal((i-1)*n+1:i*n) = cos(2 * %pi * f1 * t((i-1)*n+1:i*n));
        baseband((i-1)*n+1:i*n) = 1;
    else
        // Bit 0: use frequency f2
        fsk_signal((i-1)*n+1:i*n) = cos(2 * %pi * f2 * t((i-1)*n+1:i*n));
        baseband((i-1)*n+1:i*n) = 0;
    end
end

subplot(3,1,1);
plot(t, baseband, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Unipolar NRZ Baseband Signal');
xgrid();

subplot(3,1,2);
plot(t, cos(2 * %pi * f1 * t), 'r', 'LineWidth', 1.5);
xlabel('Time');
ylabel('Amplitude');
title('Carrier (f1 = '+string(f1)+' Hz, f2 = '+string(f2)+' Hz)');
xgrid();

subplot(3,1,3);
plot(t, fsk_signal, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Binary FSK Modulated Signal');
xgrid();
