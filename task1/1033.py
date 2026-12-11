from itertools import permutations

graph='bd dg ga fa fh hc cb be de gf eh'.split()
matrix = '234 157 147 138 268 58 23 456'.split()
for line in permutations('abcdefgh'):
    if  all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)