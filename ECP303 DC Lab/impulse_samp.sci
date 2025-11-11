f_msg = 1;
f_samp = 50;
fs = 1000;       
t = 0:1/fs:1;         

msg = sin(2 * %pi * f_msg * t);
imp_samp = zeros(t);

Ts = round(fs/f_samp);

for i = 1:Ts:length(t)
    imp_samp(i) = 1;
end

sampled = msg.*imp_samp

subplot(3,1,1)
plot(t, msg);
title("Message signal")
xlabel("Time")
ylabel("Amplitude")

subplot(3,1,2)
plot(t, imp_samp);
title("Impulse train")
xlabel("Time")
ylabel("Amplitude")

subplot(3,1,3)
plot(t, sampled);
title("sampled signal")
xlabel("Time")
ylabel("Amplitude")






