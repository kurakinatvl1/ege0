from string import printable as al
ans = []
for x in al[:35]:
    n1 = int(f'6{x}qr{x}',35)
    n2 = int(f'{x}59sh',35)
    n3 = int(f'ph{x}69yw',35)
    n = str(n1+n2+n3)
    a = int(max(n,key=lambda c: (n.count(c),c)))
    if int(n)% a**2==0:
        ans.append([x,(int(n)//a**2)])
print(max(ans))
