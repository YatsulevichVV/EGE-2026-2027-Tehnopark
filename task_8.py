from itertools import *

# alp = 'АЕКНТЦ'
# i = 1
# for a1 in alp:
#     for a2 in alp:
#         for a3 in alp:
#             for a4 in alp:
#                 for a5 in alp:
#                     word = f'{a1}{a2}{a3}{a4}{a5}'
#                     # word = a1 + a2 + a3 + a4 + a5
#                     if i % 2 == 0:
#                         if a1 not in 'АЕК':
#                             t_count = word.count('Т')
#                             if t_count >= 1:
#                                 print(i, word)
#                     i += 1

alp = 'АЕЛПРЬ'
i = 1
for el in product(alp, repeat=5):
    word = ''.join(el)
    if i % 2 == 0:
        if word[0] not in 'ЬР':
            if word.count('Л') >= 2:
                print(i, word)
                break
    i += 1

# 27281
alp = '0123456789ABC'
a = 0
lst = product(alp, repeat=5)

for i in lst:
    word = ''.join(i)
    if word.count('0') == 1 and word[0] != '0':
        double = 0
        for letter in alp:
            if word.count(letter + letter) == 0:
                double += 1
        if double == 13:
            a += 1
            print(word)
print(a)