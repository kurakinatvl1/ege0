from string import printable as alph
with open(r'..\files\24_23206.txt') as file:
    data = file.readline()

ans = 0
cnts = 0
cnt = 0
for i in data:
    if i in alph[:10:2]:
        cnt =cnts=0
    elif i=='S':
        cnts+=1
    cnt+=1
    if cnts==35:
        ans = max(ans, cnt)
print(ans)