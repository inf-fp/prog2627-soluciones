def obter_fila(tope):
    t = ""
    for j in range(1,tope+1): #=> 1,2,3,4,5,6,7
        t += str(j)
    return t

def obter_piramide(filas,invertido=True):
    t = ""
    for i in range(1,filas+1): #range(1,7) => 1,2,3,4,5,6
        TOPE = i
        if invertido == True:
            TOPE = filas+1-i
        t = t + obter_fila(TOPE)
        if i != filas:
            t = t + "\n"
    return t

# True => invertida
# False => normal
print(obter_piramide(5,True)) # "1\n12\n123"
print(obter_piramide(5,False)) # "1\n12\n123"