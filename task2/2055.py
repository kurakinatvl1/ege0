from itertools import product,permutations

def f(x,y,z,w):
    return ((z<=(not(y<=x))) or w)
for x1,x2,x3,x4,x5,x6,x7 in product([0,1],repeat = 7):
    table =[(x1,1,x2,x3),
            (x4,x5,0,0),
            (x6,0,1,x7)]
    if len(set(table))==len(table):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p,t))) for t in table]==[0,0,0]:
                print(*p,sep="")

print('x y w z')
for x in 0,1:
    for y in range(2):
        for z in [0,1]:
            for w in (0,1):
                f = (z<=(not(y<=x))) or w
                if not f:
                    print(x,y,w,z)