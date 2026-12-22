from itertools import permutations
graph = 'be ef fa ad db bc ce ca'.split()
matrix = '36 456 145 236 23 124'.split()
print('1 2 3 4 5 6')
for line in permutations('abcdef'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)