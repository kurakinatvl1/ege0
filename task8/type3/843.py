from itertools import permutations
cnt = 0
for val in set(permutations('ПАРИЖАНКА',r=9)):
    val = ''.join(val)
    if 'АА' and 'АИ' and 'ИА' not in val:
        cnt+=1
print(cnt)