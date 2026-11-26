def decimal_to_another2(num, base):
    alp = '0123456789abcdefghijklmnopqrstuvwxyz'
    bn = ''
    if num == 0:
        return '0'
    while num > 0:
        d = num % base
        num = num // base
        bn = alp[d] + bn
    return bn

def decimal_to_another(num, base):
    bn = ''
    if num == 0:
        return '0'
    while num > 0:
        d = num % base
        num = num // base
        bn = str(d) + bn
    return bn

def decimal_to_binary(num):
    bn = ''
    if num == 0:
        return '0'
    while num > 0:
        d = num % 2
        num = num // 2
        bn = str(d) + bn
    return bn

print(ord('a'))
for i in range(26):
    print(chr(i + 97))
a = int(input())
print(decimal_to_another(a, 5))
print(bin(a))
print(bin(a)[2:].count('0'))
print(oct(a))
print(hex(a))

# Пробник, вариант задания 14 №1
def compute(x):
    first = '27' + x + '98876'
    second = '26' + x + '51'
    third = '711' + x + '5'
    return int(first, 22) + int(second, 22) + int(third, 22)

alp = '0123456789abcdefghijkl'
for x in alp:
    num = compute(x)
    if num % 21 == 0:
        print(num // 21)
        break

# Пробник, вариант задания 14 №2
expr = 3 * 3125 ** 8 + 2 * 625 ** 7 - 4 * 625 ** 6 + 3 * 125 ** 5 - 2 * 25 ** 4 - 2025
print(expr)
expr_25 = decimal_to_another2(expr, 25)
print(expr_25)
print(expr_25.count('0'))

# Пробник, вариант задания 14 №3
def compute_3(x):
    return 7 ** 170 + 7 ** 100 - x

for x in range(2030, 0, -1):
    expr = compute_3(x)
    expr_7 = decimal_to_another(expr, 7)
    if expr_7.count('0') == 71:
        print(x)
        break