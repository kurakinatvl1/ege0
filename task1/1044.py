from itertools import permutations
graph = 'hd da ac cb bh hf fe eg gc ga'.split()
matrix = '258 17 56 68 138 34 26 145'.split()
print('1 2 3 4 5 6 7 8')
for line in permutations('abcdefgh'):
    if all( str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)