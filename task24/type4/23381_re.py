with open(r'..\files\24_23381.txt') as file:
    data = file.readline()
from re import finditer
pattern = r'[02468]([A-Z])\1+[02468]'
matches = [match.group() for match in finditer(pattern,data)]
print(len(max(matches,key=len)))

###################################################
ans =0
from string import ascii_uppercase
for i in ascii_uppercase:
    pattern = rf'[02468]{i}+[02468]'
    matches = [match.group() for match in finditer(pattern, data)]
    ans = max(ans,(len(max(matches, key=len))))
print(ans)