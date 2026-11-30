with open (r'..\files\24_4602.txt') as file:
    data = file.readline()
a = 'A O'
b = 'C D B'
cnt=i=ans = 0
len_data = len(data)-1
while i<len_data:
    if data[i] in b and data[i+1] in a:
        i+=2
        cnt+=1
        ans = max(ans, cnt)
    else:
        cnt = 0
        i+=1
print(ans)
