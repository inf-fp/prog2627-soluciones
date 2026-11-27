n = 5

for i in range(2,n):
    if n % i == 0:
        es_primo = "No"
        break
    else:
        es_primo = "Si"

print(es_primo) # Si/No