from itertools import product
al = sorted("апрель")
ans = []
for pos,val in enumerate(product(al,repeat=6),start=1):
    if val[0] not in 'ал' and val.count('п')>=2 and pos%2!=0:
        print(pos)
        break
