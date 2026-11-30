# with open (r'..\files\24_21717 (1).txt') as file:
#     data = file.readline()
# data = data.split('RSQ')
# ans = 10**10
# for i in range(1,len(data)-128-1):
#     line = 'RSQ'+ 'RSQ'.join(data[i:i+129])+'RSQ'
#     next = data[i+129]
#     for j in range(len(next)):
#         if next[j] != 'Q':
#          ans = min(ans,len(line)+j+1)
#         else:
#             ans = min(ans, (len(line) + j + 1+ len(next))
#          break
# print(ans)