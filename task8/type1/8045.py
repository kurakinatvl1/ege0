from itertools import product
for pos,val in enumerate(product(sorted('гранит'),repeat=6),start=1):
    val = ''.join(val)
    if pos%2!=0 and val[0] not in 'ига' and val.count('а')==1:
        print(pos)
        break
