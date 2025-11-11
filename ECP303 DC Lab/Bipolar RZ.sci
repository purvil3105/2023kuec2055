// Bipolar RZ Line Coding in Scilab

clc;
clear;
close;


bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0]

Tb = 1;           
n = 100;           
t = 0:Tb/n:Tb*length(bits)-(Tb/n);

bipolar_rz = zeros(1, length(t));
last_polarity = -1; 

for i = 1:length(bits)
    if bits(i) == 1 then
        last_polarity = -last_polarity; 
        
        bipolar_rz((i-1)*n+1:(i-1)*n+n/2) = last_polarity;
  
        bipolar_rz((i-1)*n+n/2+1:i*n) = 0;
    else
     
        bipolar_rz((i-1)*n+1:i*n) = 0;
    end
end


plot(t, bipolar_rz, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Bipolar RZ Line Coding');
xgrid();
