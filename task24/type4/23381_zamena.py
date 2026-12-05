with open(r'..\files\24_23381.txt') as file:
    data = file.readline()

from string import printable as alph
from string import ascii_uppercase as a
for i in alph[:10:2]:
    data = data.replace(i,f'* *')
data = data.split()
ans = 0
for i in data:
    if i[0]==i[-1]=='*':
        if len(set(data[1:-1]))==1:
            if data[1] in a:
                ans = max(ans,len(data))
print(ans)