from itertools import product
from string import printable as alp
cnt = 0
for val in product(alp[:15],repeat=5):
    val = ''.join(val)
    if val.count('8') ==1 and val[0]!='0' :
        for x in alp[10:15]:
            val = val.replace(x,'*')
        if val.count('*') >=2 :
            cnt+=1
print(cnt)