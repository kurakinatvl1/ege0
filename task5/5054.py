ans = []
for n in range(17,10000):
    r = f"{n:b}"
    if int(r)%2==0:r='10'+r
    else:r= '1'+r+'01'
    r = int(r,2)
    ans.append(r)
print(min(ans))
