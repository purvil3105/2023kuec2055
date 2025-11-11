// Manchester Line Coding in Scilab

clc;
clear;
close;
bits = [1 0 1 1 0 0 1 0 1 0 1 1 0 0];


Tb = 1;          
n = 100;         
t = 0:Tb/n:Tb*length(bits)-(Tb/n);  


manchester = zeros(1, length(t));

for i = 1:length(bits)
    if bits(i) == 1 then
        manchester((i-1)*n+1:(i-1)*n+n/2) = 1;
        manchester((i-1)*n+n/2+1:i*n) = -1;
    else
        manchester((i-1)*n+1:(i-1)*n+n/2) = -1;
        manchester((i-1)*n+n/2+1:i*n) = 1;
    end
end


plot(t, manchester, 'LineWidth', 2);
xlabel('Time');
ylabel('Amplitude');
title('Manchester Line Coding');
xgrid();
