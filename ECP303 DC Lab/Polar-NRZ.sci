

n_bits = 10;
n = 50;
Tb = 1;
data = zeros(1, n_bits);
for i=1:n_bits
    data(i) = round(rand());
end
t = 0:Tb/n:Tb*n_bits - Tb/n;
polar_nrz = zeros(1, length(t));
for i=1:n_bits
    for j=1:n
        idx = (i-1)*n + j;
        if data(i) == 1 then
            polar_nrz(idx) = 1;
        else
            polar_nrz(idx) = -1;
        end
    end
end

plot(t, polar_nrz);
xlabel('Time (s)');
ylabel('Amplitude');
title('Polar NRZ Signal');
axis([0 Tb*n_bits -1.5 1.5]);
grid();
