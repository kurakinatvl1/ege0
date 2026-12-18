from itertools import permutations
graph = 'ge ea ah hb bf fg gd ed ac ch cf'.split()
matrix = '247 148 467 123 68 358 13 256'.split()
print('1 2 3 4 5 6 7 8')
for line in permutations('abcdefgh'):
     if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
         print(*line)