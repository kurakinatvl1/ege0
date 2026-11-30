ans =0
for n in range(10000,100000):
    cnt0 = 0
    cnt1=0
    while n:
        if n%7==0:cnt0+=1
        elif n%7==1:cnt1+=1
        n//=7
    if cnt0==1 and cnt1<=2:
        ans+=1
print(ans)