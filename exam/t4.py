

def conv(num,sys):
    res = ''
    while num:
     res+= str(num%sys)
     num//=sys
    return res[::-1]
ans = 0
mina = 10000
for n in range(10,10000):
    r = conv(n,3)
    if n%2==0:
        r += r[-2:]
    else:
        r += conv(sum(map(int,r)),3)
    r = int(r,3)
    if r < mina:
        mina = r
        ans = n
print(ans)
