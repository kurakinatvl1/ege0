for n in range(1,10000):
    r = f'{n:b}'
    r+= str(r.count('1')%2)
    r+= str(r.count('1')%2)
    r = int(r,2)
    if r>253:
        print(n)
        break
