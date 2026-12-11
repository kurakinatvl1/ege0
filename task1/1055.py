from itertools import permutations

graph='ch ha ad df fb bc he ea eb gd gf'.split()
matrix = '567 38 248 367 168 145 14 235'.split()
for line in permutations('abcdefgh'):
    if  all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)