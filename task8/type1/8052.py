from itertools import product
for pos,val in enumerate(product(sorted('акцент'),repeat=5),start = 1):
    val = ''.join(val)
    if val[0] not in 'аке' and val.count('ц')>=2 and pos%2==0:
        print(pos)
        break

