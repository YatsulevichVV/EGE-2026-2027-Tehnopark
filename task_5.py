def decimal_to_another(x, base):
    s = ''
    while x > 0:
        d = x % base
        x /= base
        s = str(d) + s
    return s

def alg(N):
    b = bin(N)[2:]  # Шаг 1 алгоритма

    # Шаг 2 алгоритма
    if N % 2 == 0:
        b = '11' + b + '11'
    else:
        b = '1' + b + '00'

    R = int(b, 2)   # Шаг 3
    return R

for N in range(10000):
    R = alg(N)
    if R > 95:
        print(N, R)
