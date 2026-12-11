from itertools import permutations
graph = 'hd da ac cb bh hf fe eg gc ga'.split()
matrix = '368 34 126 27 67 135 458 17'.split()
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)