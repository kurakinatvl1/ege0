from string import printable as alp
for x in alp[:29]:
    n1 = int(f'463{x}7921',29)
    n2 = int(f'8241{x}153',29)
    n = n1+n2
    if n%28==0:
        print(n//28)
        break
