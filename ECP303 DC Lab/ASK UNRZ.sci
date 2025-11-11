// ASK (Amplitude Shift Keying) using Unipolar NRZ in Scilab

clc;
clear;
close;

bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0];


Tb = 1;                 
fc = 5;                 
n = 100;                
t = 0:Tb/n:Tb*length(bits)-(Tb/n);  


unipolar_nrz = zeros(1, length(t));
for i = 1:length(bits)
    if bits(i) == 1 then
        unipolar_nrz((i-1)*n+1:i*n) = 1; 
    else
        unipolar_nrz((i-1)*n+1:i*n) = 0; 
    end
end


carrier = cos(2 * %pi * fc * t);


ask_signal = unipolar_nrz .* carrier;


subplot(3,1,1);
plot(t, unipolar_nrz, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Unipolar NRZ Baseband Signal');
xgrid();

subplot(3,1,2);
plot(t, carrier, 'r', 'LineWidth', 1.5);
xlabel('Time');
ylabel('Amplitude');
title('Carrier Signal');
xgrid();

subplot(3,1,3);
plot(t, ask_signal, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('ASK (Amplitude Shift Keying) Modulated Signal');
xgrid();
