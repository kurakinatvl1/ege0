from itertools import permutations
graph = 'аб бв вж жг гд де еб бж жд еж'.split()
matrix = '47 46 6 12567 467 2345 145'.split()
for line in permutations('абвгдеж'):
        if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
            print(*line)