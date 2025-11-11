

clc;
clear;
close;


bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0];


Tb = 1;              
n = 100;             
t = 0:Tb/n:Tb*length(bits)-(Tb/n);


bipolar_nrz = zeros(1, length(t));
last_polarity = -1;  

for i = 1:length(bits)
    if bits(i) == 1 then
        last_polarity = -last_polarity;
        bipolar_nrz((i-1)*n+1:i*n) = last_polarity;
    else
        bipolar_nrz((i-1)*n+1:i*n) = 0; 
    end
end


plot(t, bipolar_nrz, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Bipolar NRZ Line Coding');
xgrid();
