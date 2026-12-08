
for n in range(1,10000):
    r = f'{n:b}'
    if int(r)%2 == 0:
     r = '10'+r
    else:
       r = '1'+r +'01'
    r = int(r,2)
    if r>=190:
        print(n)
        break