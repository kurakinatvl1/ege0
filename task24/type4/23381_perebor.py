with open(r'..\files\24_23381.txt') as file:
    data = file.readline()
from string import printable as alph
ans = cnt = 0
flag = 1
for i in range(len(data)-1):
    if data[i] in alph[:10:2]:
        cnt=2
        flag = 1
        if flag:ans = max(ans,cnt)
    elif data[i+1] in alph[:10:2]:cnt+=1
    elif data[i]==data[i+1]:
       cnt+=1
    else:
        flag = 0
print(ans)