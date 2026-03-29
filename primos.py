"""
Fichero: primos.py
Descripción: Funciones para cálculos con números primos, MCM y MCD.

Tests unitarios:
>>> [ numero for numero in range(2, 50) if esPrimo(numero) ]
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

>>> primos(50)
(2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)

>>> descompon(36 * 175 * 143)
(2, 2, 3, 3, 5, 5, 7, 11, 13)

>>> mcm(90, 14)
630

>>> mcd(924, 780)
12

>>> mcm(42, 60, 70, 63)
1260

>>> mcd(840, 630, 1050, 1470)
210
"""

#importamos libreria math para utilizar función sqrt() correspondiente a operación raíz
import math

#utilizamos planteamiento de resolución de búsqueda de si número es primo o no ya visto en EDOO
def esPrimo(numero):
    if numero < 2: #el 0 y el 1 no los consideramos números primos, además con este paso si fuera negativo el número, también responderiamos a ese caso
        raise TypeError('El valor debe ser natural y mayor que uno')
    for i in range(2, int(math.sqrt(numero)) + 1): #en este paso ya sabemos que lógicamente puede ser dividido por si mismo y por 1, ahora buscaremos si hay alguno más
        if numero % i == 0:
            return False # Encontramos un divisor, no es primo
    return True # No encontramos divisores, sí es primo

def primos(numero):
    #partimos de una lista para poder trabajar libremente sin las ataduras de las tuplas
    tup=[]
    #bucle for para revisar los valores uno a uno si es primo aplicando el subprograma anterior
    for i in range(2, numero):
        if esPrimo(i):
            #añadimos el valor a la lista si es primo
            tup.append(i)
    #convertimos la lista en una tupla
    tup=tuple(tup)
    #devolvemos la tupla
    return tup

def descompon(numero):
    if numero < 2:
        return ()
    #lista para trabajar mejor que con tupla
    lista=[]
    #bucle for con rango correspondiente a los valores extraidos funcion primos(valores primos menores a él mismo)
    for i in primos(numero):
        #bucle while para dividir sus valores primos
        while numero % i ==0:
            #añadimos valor a nuestra lista
            lista.append(i)
            #dividimos numero por el primo actual y volvemos a hacer el bucle para ver si seguimos
            numero//=i
        #en cuanto lleguemos a 1, terminamos
        if numero==1:
            break
    #convertimos en este paso la lista a tupla
    return tuple(lista)

def entero(numero):
    if numero%1==0:
        return True
    else:
        raise TypeError('El valor debe ser natural')


def mcm(*numero):
    for n in numero:
        entero(n)
    
    # Para el MCM el límite es el más grande de todos
    limite = max(numero)
    lista_primos = primos(limite)
    
    valores = list(numero)
    resultado = 1
    i = 0
    
    # Seguimos hasta que todos los números de la lista se hayan convertido en 1
    while any(n > 1 for n in valores):
        p = lista_primos[i]
        
        sirve = False
        for j in range(len(valores)):
            if valores[j] % p == 0:
                valores[j] //= p
                sirve = True # Si dividió al menos a uno, este primo entra en el MCM
        
        if sirve:
            resultado *= p
            # No sumamos i, puede que el mismo primo sirva otra vez
        else:
            i += 1
            
    return resultado

def mcd(*numero):
    for n in numero:
        entero(n)
    
    # El límite es el más pequeño (si un divisor es mayor que el pequeño, no sirve)
    limite = min(numero)
    lista_p = primos(limite)
    
    valores = list(numero)
    resultado = 1
    i = 0
    
    while i < len(lista_p):
        p = lista_p[i]
        
        # CONDICIÓN MCD: El primo p debe dividir a CADA UNO de la lista
        if all(n % p == 0 for n in valores):
            resultado *= p
            # Dividimos todos los elementos de la lista
            for j in range(len(valores)):
                valores[j] //= p
            # No sumamos i, por si el primo se repite
        else:
            i += 1
    return resultado

#para realizar el test
if __name__ == "__main__":
    import doctest
    doctest.testmod()