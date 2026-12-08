from itertools import product
from string import printable as alp
ans = 0

for val in (product(alp[:7],repeat = 7)):
    if val[0]!='0':
        val = ''.join(val)
        for i in alp[:7:2]:
            val = val.replace(i,'*')
        if val.count('*')==2:
            ans+=1

print(ans)