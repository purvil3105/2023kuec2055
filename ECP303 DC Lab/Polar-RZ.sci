n_bits = 10;
n = 50;
Tb = 1;

data = zeros(1, n_bits);
for i=1:n_bits
    data(i) = round(rand());
end

t = 0:Tb/n:Tb*n_bits - Tb/n;
polar_rz = zeros(1, length(t));
for i=1:n_bits
    for j=1:n
        idx = (i-1)*n + j;
        if data(i) == 1 then
            if j <= n/2 then
                polar_rz(idx) = 1;
            else
                polar_rz(idx) = 0;
            end
        else
            if j <= n/2 then
                polar_rz(idx) = -1;
            else
                polar_rz(idx) = 0;
            end
        end
    end
end

plot(t, polar_rz);
xlabel('Time (s)');
ylabel('Amplitude');
title('Polar RZ Signal');
axis([0 Tb*n_bits -1.5 1.5]);
