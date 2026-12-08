from itertools import product
alph = sorted('дгиашэ')
ans = 0

for val in (product(alph,repeat = 5)):
    val = ''.join(val)
    if val[0] in 'иаэ' or val[-1] in 'дгш':
        continue
    ans+=1
print(ans)