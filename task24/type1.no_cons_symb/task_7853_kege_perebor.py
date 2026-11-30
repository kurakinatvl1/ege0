with open(r'..\files\24_7853.txt') as file:
    data = file.readline()
cnt, ans = 2, 0
a = 'NOT'
for i in range(len(data)-2):
    if data[i] in a and data[i+2] in a:
        cnt = 2
    else:
        cnt += 1
    ans = max(ans, cnt)
print(ans)