from itertools import permutations
graph = 'ав ве ек кд дб ба бв дг ге гк'.split()
matrix = '457 346 24 123 167 257 156'.split()
print('1 2 3 4 5 6 7')
for line in permutations('абвгдек'):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)
