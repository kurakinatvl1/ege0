from string import printable as al
print(al[:36])
for p in range(al.index('t')+1, 37):
    for s in range(al.index('b')-2+1, 35):
        n1 = int('r4', p - 1)
        n2 = int('b0', s + 2)
        n3 = int('t3nk4', p)
        if n1 + n2 + n3 == 23593399:
            print(p * s)