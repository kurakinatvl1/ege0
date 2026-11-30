from re import finditer


with open(r'..\files\24_19967.txt') as file:
    data = file.readline()

n =  r'([1-9][0-9]*|0)'
pattern = rf'(AFD({n}[\+\*])+{n})'

matches = [match.group() for match in finditer(pattern,data)]
print(len(max(matches,key=len)))