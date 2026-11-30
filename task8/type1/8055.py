from itertools import product, repeat

alph = sorted('солнце')
for pos,val in enumerate(product(alph,repeat=6),start=1):
    if val[0] not in 'цн' and (val.count('ц')==val.count('н')==1) and pos%2!=0:
        print(pos)
