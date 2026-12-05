from math import prod
for n in range(10_000,100_000):
    n = 92745
    r1 = (int(max(str(n)))+int(min(str(n))))**2
    r2 =  prod(int(i) for i in str(n) if int(i)%2==0)
    if r1>=r2:
        r = str(r1)+str(r2)
    else:
        r = str(r2)+str(r1)
    if r == '12116':
        print(n)
        break