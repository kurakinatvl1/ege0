from string import printable as alp
for x in alp[:29:]:
    n1 = int(f'923{x}874',29)
    n2 = int(f'524{x}6152',29)
    n = n1+n2
    if n%28==0:
        print(n//28)
