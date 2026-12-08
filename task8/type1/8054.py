from itertools import product
cnt = 0
for pos,val in enumerate(product(sorted('цветок'),repeat=6),start=1):
    val = ''.join(val)
    if val.count('в')==val.count('е')==val.count('к')==0:
        if val.count('ц')==1 and val.count('т')==2 and pos%2!=0:
            cnt+=1
print(cnt)