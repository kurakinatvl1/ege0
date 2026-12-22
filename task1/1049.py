from itertools import permutations
graph = 'gb ba ah hf fe eg gc cb cd df'.split()
matrix = '47 458 67 125 246 35 138 27'.split()
print('1 2 3 4 5 6 7 8')
for line in permutations('abcdefgh'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)
