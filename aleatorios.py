class Aleat:
    """
    Implementació d'algoritme LGC amb clase iterable
    
    Atributs:
        m (int): mòdul
        a (int): Multiplicador
        c (int): Increment
        x (int): Estat actual de la secuència (llavor/valor generat)

    Mètodes:
        __next__(): Calcula i retorna el següent número de la secuència
        __iter__(): Retorna el propi objecte per a cumplir el protocol iterador
        __call__(seed): Reinicia la secuència amb una nova llavor
    
    Proves unitàries:
    >>> rand = Aleat(m=32, a=9, c=13, x0=11)
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    16
    29
    18
    15
    >>> rand(29)
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    18
    15
    20
    1
    """
    
    """
    Definim primer def ___init__ perque inicialitzi els valors que arriben.
    Els hi donem un valor per defecte en la propia definició del mètode, i si algú els dona un valor
    senzillament el valor per defecte serà substituït.
    Utilitzem self. per cada objecte que es defineix tindrà el seu valor, sinó tots compartirien valors
    Valors a partir del * obliguen a ser cridats per clau, m=blabla, a= blabla.....
    """
    def __init__(self,*, m=2**48, a=25214903917, c=11, x0=1212121):
        self.m = m
        self.a = a
        self.c = c
        self.x0 = x0
        self.x = x0

    """
    Definim mètode __next__() per obtenir el valor actual x y alhora s'actualitza el valor anterior x0
    """
    def __next__(self):
        self.x = ((self.a * self.x) + self.c) % self.m 
        return self.x

    """
    Definim mètode __call__() per reiniciar valors inicial i actual, x0 i x
    """
    def __call__(self, x0):
        self.x0 = x0
        self.x = x0

    """
    Retorna el mateix objecte com a iterador
    """
    def __iter__(self):
        return self


def aleat(*, m=2**48, a=25214903917, c=11, x0=1212121):
    """
    Funció generadora que implementa l'algoritme LGC.

    Arguments (només per clau):
    per defecte valors POSIX
        m (int): Mòdul.
        a (int): Multiplicador 
        c (int): Increment
        x0 (int): Llavor inicial.

    Yields:
        int: El següent número pseudoaleatori en la secuència.

    Proves unitàries:
    >>> rand = aleat(m=64, a=5, c=46, x0=36)
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    34
    24
    38
    44
    >>> rand.send(24)
    38
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    44
    10
    32
    14
    """
    x = x0
    while True:
        x = (a * x + c) % m
        # Al utilitzar yield, podem rebre un valor mitjançant .send()
        nueva_x = yield x
        if nueva_x is not None:
            x = nueva_x

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)