
n_bits = 10;
n = 50;
Tb = 1;

data = zeros(1, n_bits);
for i=1:n_bits
    data(i) = round(rand());
end

t = 0:Tb/n:Tb*n_bits - Tb/n;
rz_signal = zeros(1, length(t));

for i=1:n_bits
    for j=1:n
        idx = (i-1)*n + j;
        if data(i) == 1 then
            if j <= n/2 then
                rz_signal(idx) = 1;
            else
                rz_signal(idx) = 0;
            end
        else
            rz_signal(idx) = 0;
        end
    end
end

plot(t, rz_signal);
xlabel('Time (s)');
ylabel('Amplitude');
title('Unipolar RZ Signal');
axis([0 Tb*n_bits -0.2 1.2]);
grid();
