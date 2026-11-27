def es_primo(n):
    for i in range(2,n):
        if n % i == 0:
            return False
    return True


for i in range(2,201):
    if es_primo(i) == True:
        print(i)