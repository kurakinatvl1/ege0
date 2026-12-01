from string import printable as al
from itertools import product
cnt =0
for val in product(al[:7],repeat = 5) :
    val = ''.join(val)
    if val[0]!='0' and val.count('0')==1 and val.count('1')<=2:
        cnt+=1
print(cnt)