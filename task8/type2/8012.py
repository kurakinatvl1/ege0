from string import printable as alp
from itertools import product
cnt = 0
for val in product(alp[:7],repeat=5):
    if val.count('6')==1:
        for i in val:
            if i