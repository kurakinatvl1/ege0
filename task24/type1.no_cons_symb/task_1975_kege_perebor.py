# data = 'ppp**pp*pp***111' НЕТ ИДУЩИХ ПОДРЯД СИМВОЛОВ
with open(r'..\files\24_1975.txt') as file:
    data = file.readline()

cnt,ans = 1,0

for i in range(len(data)-1):
    if data[i]+data[i+1] == 'PP' or data[i:i+2] == 'PP':
        cnt = 1
    else:
        cnt += 1
    ans = max(ans, cnt)

print(ans)