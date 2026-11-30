with open (r'..\files\24_4602.txt') as file:
    data = file.readline()
a = 'AO'
b = 'CDB'
for i in a:
    data = data.replace(i,'1')
for i in b:
    data = data.replace(i,'2')
data = data.replace('21','*')
data = data.replace('1',' ')
data = data.replace('2',' ')
data = data.split()
print(len(max(data,key=len)))