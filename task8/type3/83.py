from itertools import product
al = sorted('берск')
cnt = 0
for i in range(5,8):
    for val in product(al, repeat=i):
        cnt += 1
print(cnt)