
from itertools import permutations

graph='ae eh hg gc cf fa ed db hb bg df'.split()
matrix = '367 568 18 58 247 127 156 234'.split()
for line in permutations('abcdefgh'):
    if  all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)