with open(r'..\files\24_2942.txt') as file:
    data = file.readline()
for i in 'AB','AC':
    data = data.replace(i,'*')
for j in 'ABC':
    data = data.replace(j,' ')

data = data.split()
print(len(max(data,key=len)))