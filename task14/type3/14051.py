for x in range(1,27001):
    n = 3*27**9 + 2*27**6 + 27**3 - x
    cnt = 0
    while n:
        if n%27==0:cnt+=1
        n//=27
    if cnt==6:
        print(x)
        break