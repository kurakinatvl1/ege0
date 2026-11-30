with open (r'..\files\24_1866.txt') as file:
    data = file.readline()
cnt, ans = 1, 0
for i in range(len(data)-1):
    if data[i]+data[i+1]=='ad' or data[i]+data[i+1]=='da':
        cnt = 1
    else:
        cnt += 1
    ans = max(ans, cnt)
print(ans)