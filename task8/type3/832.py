from itertools import product
alp = 'моль'
cnt =0
for val in product(alp,repeat=5):
    val = ''.join(val)
    if 'оь' in val or 'ьь' in val or val[0]=='ь' :
        continue
    else:cnt+=1
print(cnt)