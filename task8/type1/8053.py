from itertools import product, repeat

alp = sorted('планер')
for pos,val in enumerate(product(alp,repeat=6), start=1):
    if val.count('п')==val.count('р')==0 and val.count('а')==2 and val.count('н')==1 and pos%2!=0:
        print(pos)


