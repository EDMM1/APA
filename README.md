# Segunda tarea de APA 2026: Manejo de números primos

> [!Caution]
>
> El objetivo de esta tarea es manejar los tipos de datos y las estructuras de control de flujo de
> Python. Existen bibliotecas que resuelven los apartados del enunciado de una manera más eficiente
> y, sin duda, más sencilla, pero su uso está prohibido.
>
> Además, se valorará también el uso de Markdown en la redacción del fichero README.md; en concreto,
> la inclusión de código fuente con las herramientas propias de Markdown para su realce sintáctico, y
> la inclusión de imágenes con las capturas de pantalla solicitadas. El fichero README.md deberá ser
> visualizado correctamente desde la página principal del repositorio GitHub del alumno sin ninguna
> intervención por parte del profesor.
>
> Dispone del fichero MARKDOWN.md con información básica para el uso de Markdown, así como con enlaces
> a la documentación oficial del mismo.
>
> ¿Quiere saber más?, consulte con el profesorado.
  
## Nom i cognoms

> [!Important]
> Introduzca a continuación su nombre y apellidos:
>
> Edgar Milián Marín

## Fichero `primos.py`

- El alumno debe escribir el fichero `primos.py` que incorporará distintas funciones relacionadas con el manejo
  de los números primos.

- El fichero debe incluir una cadena de documentación que incluirá el nombre del alumno y los tests unitarios
  de las funciones incluidas.

- Cada función deberá incluir su propia cadena de documentación que indicará el cometido de la función, los
  argumentos de la misma y la salida proporcionada.

- Se valorará lo pythónico de la solución; en concreto, su claridad y sencillez, y el uso de los estándares marcados
  por PEP-8. También se valorará su eficiencia computacional.

### Determinación de la *primalidad* y descomposición de un número en factores primos

Incluya en el fichero `primos.py` las tres funciones siguientes:

- `esPrimo(numero)`   Devuelve `True` si su argumento es primo, y `False` si no lo es.
  - Se debe considerar que `numero` es un número natural y mayor que uno.
  - En caso contrario, la función debe elevar la excepción `TypeError` y finalizar la ejecución.
- `primos(numero)`    Devuelve una **tupla** con todos los números primos menores que su argumento.
- `descompon(numero)` Devuelve una **tupla** con la descomposición en factores primos de su argumento.

### Obtención del mínimo común múltiplo y el máximo común divisor

Usando las tres funciones del apartado anterior (y cualquier otra que considere conveniente añadir), escriba otras
dos que calculen el máximo común divisor y el mínimo común múltiplo de sus argumentos:

- `mcm(numero1, numero2)`:  Devuelve el mínimo común múltiplo de sus argumentos.
- `mcd(numero1, numero2)`:  Devuelve el máximo común divisor de sus argumentos.

Estas dos funciones deben cumplir las condiciones siguientes:

- Aunque se trate de una solución sub-óptima, en ambos casos deberá partirse de la descomposición en factores
  primos de los argumentos usando las funciones del apartado anterior.

- Aunque también sea sub-óptimo desde el punto de vista de la programación, ninguna de las dos funciones puede
  depender de la otra; cada una debe programarse por separado.

### Obtención del mínimo común múltiplo y el máximo común divisor para un número arbitrario de argumentos

Modifique las funciones `mcm()` y `mcd()`, para que calculen el mínimo común múltiplo y el máximo común divisor
para un número arbitrario de argumentos:

- `mcm(*numeros)`:  Devuelve el mínimo común múltiplo de sus argumentos.
- `mcd(*numeros)`:  Devuelve el máximo común divisor de sus argumentos.

### Tests unitarios

La cadena de documentación del fichero debe incluir los tests unitarios de las cinco funciones. En concreto, deberán
comprobarse las siguientes condiciones:

- `esPrimo(numero)`:  Al ejecutar `[ numero for numero in range(2, 50) if esPrimo(numero) ]`, la salida debe ser
                      `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`.
- `primos(numeor)`: Al ejecutar `primos(50)`, la salida debe ser `(2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)`.
- `descompon(numero)`: Al ejecutar `descompon(36 * 175 * 143)`, la salida debe ser `(2, 2, 3, 3, 5, 5, 7, 11, 13)`.
- `mcm(num1, num2)`: Al ejecutar `mcm(90, 14)`, la salida debe ser `630`.
- `mcd(num1, num2)`: Al ejecutar `mcd(924, 780)`, la salida debe ser `12`.
- `mcm(numeros)`: Al ejecutar `mcm(42, 60, 70, 63)`, la salida debe ser `1260`.
- `mcd(numeros)`: Al ejecutar `mcd(840, 630, 1050, 1470)`, la salida debe ser `210`.

### Entrega

#### Ejecución de los tests unitarios

Inserte a continuación una captura de pantalla que muestre el resultado de ejecutar el fichero `primos.py` con la opción
*verbosa*, de manera que se muestre el resultado de la ejecución de los tests unitarios.
![Captura tests unitarios](img/capt.png)

#### Código desarrollado

Inserte a continuación el contenido del fichero `primos.py` usando los comandos necesarios para que se realice el
realce sintáctico en Python del mismo.
``` python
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
```
#### Subida del resultado al repositorio GitHub ¿y *pull-request*?

El fichero `primos.py`, la imagen con la ejecución de los tests unitarios y este mismo fichero, `README.md`, deberán
subirse al repositorio GitHub mediante la orden `git push`. Si los profesores de la asignatura consiguen montar el
sistema a tiempo, la entrega se formalizará realizando un *pull-request* al propietario del repositorio original.

El fichero `README.md` deberá respetar las reglas de los ficheros Markdown y visualizarse correctamente en el repositorio,
incluyendo la imagen con la ejecución de los tests unitarios y el realce sintáctico del código fuente insertado.
