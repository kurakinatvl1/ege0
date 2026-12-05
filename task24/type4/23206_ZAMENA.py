# from string import printable as alph
#
# with open(r'..\files\24_23206.txt') as file:
#     data = file.readline()
#
# for i in alph[:10:2]:
#     data = data.replace(i, ' *')
# data = data.split()
#
# ans = 0
# for line in data:
#     if line[0] != '*': continue
#
#     cnt_S = line.count('S')
#     len_line = len(line)
#
#     while cnt_S > 35:
#         if line[-1] == 'S': cnt_S -= 1
#         len_line -= 1
#         line = line[:-1]
#
#         if cnt_S == 35:
#             ans = max(ans, len_line)
#
#















with open(r'..\files\24_23206.txt') as file:
    data = file.readline()
from string import printable as alph
m = 0
for i in alph[:10:2]:
    data = data.replace(i," *")
data = data.split()
for l in data:
    if l[0]!='*':continue
    cnts = l.count('S')
    if l.count('S')==35:
        m = max(m,len(l))
    elif cnts>35 and len(l)>m:
        while l.count('S')>=35 and len(l)>m:
            if l[-1]=='S':cnts-=1
            l = l[:-1]
        m = max(m, len(l))

print(m)
