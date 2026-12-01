# from string import printable as alp
# from itertools import product
# cnt = 0
# for val in product(alp[:7],repeat=6):
#     val = ''.join(val)
#     if val[0]!='0' and val.count('6')==1:
#         for x in alp[:7:2]:
#             val = val.replace(x, '*')
#         for y in alp[1:7:2]:
#             val = val.replace(y, '+')
#         if '**' not in val and '++' not in val:
#             cnt += 1
# print(cnt)


# from string import printable as alp
# from itertools import product
# cnt = 0
# for val in product(alp[:7],repeat=6):
#     val = ''.join(val)
#     if val[0]!='0' and val.count('6')==1:
#         a = ''
#         for i in range(len(val)):
#             if int(val[i])%2==0:
#                 a+='*'
#             else:
#                 a+='+'
#         if '**' not in a and '++':
#             cnt += 1
# print(cnt)