def contar_veces_numero(n, d):
    veces = 0 # contador de veces que aparece 'd'
    for i in range(len(str(n))):
        digito = n%10 # Extrae último dígito
        n = n//10 # Quita último número de 'n'
        if digito == d:
            veces += 1
    return veces

def digito_mas_frecuente(n: int) -> int:
    df = 0 # dígito más frecuente
    veces = 0

    for i in range(10):
        veces_actual = contar_veces_numero(n,i)
        if veces_actual > veces:
            df = i
            veces = veces_actual

    return df

print(digito_mas_frecuente(122333))
print(digito_mas_frecuente(1122))
print(digito_mas_frecuente(9988776))
print(digito_mas_frecuente(1000))

