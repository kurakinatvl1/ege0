# print('x y z w')
# for x in 0,1:
#     for y in 0,1:
#         for z in 0,1:
#             for w in 0,1:
#                 F = ((z<=x)<=(x==y)) or not w
#                 if not F:print(x,y,z,w)
###################################################################################
from itertools import product,permutations
def f(x,y,w,z):
    return ((z<=x)<=(x==y)) or not w
for x1,x2,x3,x4,x5 in product([0,1],repeat=5):
    table = [(x1,0,1,0),
             (0,x2,x3,0),
             (x4,1,1,x5)]
    if len(set(table))==len(table):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p,t))) for t in table]==[0,0,0]:
                print(*p,sep='')