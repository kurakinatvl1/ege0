from itertools import product
from string import printable as alp
ans = 0
for n in product(alp[:9],repeat=5):
    n = ''.join(n)
    if n[0]!='0' and n.count('5') == 1:
        if all(i+i not in n for i in alp[:9] ):
            ans += 1
print(ans)