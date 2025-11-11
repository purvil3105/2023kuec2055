//psk

bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0];

Tb = 1;
n = 100;
t = 0:Tb/n:Tb*length(bits)-(Tb/n);

fc = 3;

bpsk_signal = zeros(1, length(t));
baseband = zeros(1, length(t));
for i = 1:length(bits)
    if bits(i) == 1 then
        bpsk_signal((i-1)*n+1:i*n) = cos(2 * %pi * fc * t((i-1)*n+1:i*n))
        baseband((i-1)*n+1:i*n) = 1;
    else
        bpsk_signal((i-1)*n+1:i*n) = cos(2 * %pi * fc * t((i-1)*n+1:i*n) + %pi);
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
plot(t, cos(2 * %pi * fc * t), 'LineWidth', 1.5);
xlabel('Time');
ylabel('Amplitude');
title('Carrier Signal');
xgrid();

subplot(3,1,3);
plot(t, bpsk_signal, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Binary PSK (BPSK) Modulated Signal');
xgrid();
