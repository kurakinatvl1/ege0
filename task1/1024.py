from itertools import permutations

graph='hf fe ed dg ga ah fb bc cg hb'.split()
matrix = '478 38 256 15 34 37 168 127'.split()
for line in permutations('abcdefgh'):
    if  all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)