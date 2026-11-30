with open (r'..\files\24_7600.txt') as file:
    data = file.readline()
cnt, ans = 1, 0
a = 'QRS'
for i in range(len(data)):
    if data[i] in a and data[i+1] in a:
        cnt = 1
    else:
        cnt += 1
    ans = max(ans, cnt)
print(ans)