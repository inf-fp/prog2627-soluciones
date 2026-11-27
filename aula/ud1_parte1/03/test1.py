c0 = 0
c1 = 0
c2 = 0
c3 = 0
c4 = 0
c5 = 0
c6 = 0
c7 = 0
c8 = 0
c9 = 0

n = 788999

for i in range(len(str(n))):
    digito = n%10
    n = n//10
    if digito == 0:
        c0 += 1
    elif digito == 1:
        c1 += 1
    elif digito == 2:
        c2 += 1
    elif digito == 3:
        c3 += 1
    elif digito == 4:
        c4 += 1
    elif digito == 5:
        c5 += 1
    elif digito == 6:
        c6 += 1
    elif digito == 7:
        c7 += 1
    elif digito == 8:
        c8 += 1
    elif digito == 9:
        c9 += 1

print(c0)
print(c1)
print(c2)
print(c3)
print(c4)
print(c5)
print(c6)
print(c7)
print(c8)
print(c9)

print("----")
print(max(c0,c1,c2,c3,c4,c5,c6,c7,c8,c9))