def es_primo(n):
    for i in range(2,n):
        if n % i == 0:
            return False
    return True


num = 11
num = num + 1

while es_primo(num) == False:
    num = num + 1

print(num)