from itertools import product
cnt = 0
from string import printable as alp
for val in set(product(alp[:14],repeat=5)):
    val = ''.join(val)
    if val[0]!='0':
        for i in val:
            if int(i,14)>10:
                val = val.replace(i,'*')
        if val.count('*')<=3 and val.count('9')==1:cnt+=1
print(cnt)