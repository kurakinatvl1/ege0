from itertools import permutations
graph = 'ab bh hf fd dc ce ea ah eg gf gc'.split()
matrix = '567 348 278 27 168 15 134 235'.split()
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)