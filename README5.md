# Sonido estéreo y ficheros WAVE

## Nom i cognoms

> [!Important]
> Introduzca a continuación su nombre y apellidos:
>
> Edgar Milián Marín

## Aviso Importante

> [!Caution]
> 
> El objetivo de esta tarea es manejar la lectura y escritura de ficheros binarios. Para ello, sólo se
> permite el uso de las funciones de la biblioteca `struct`. Aunque existen distintas bibliotecas que
> permiten manejar los ficheros WAVE de una manera más eficiente y sencilla, su uso está prohibido.
>
> ¿Quiere saber más?, consulte con el profesorado.

## Fecha de entrega: 24 de mayo a medianoche

## El formato WAVE

El formato WAVE es uno de los más extendidos para el almacenamiento y transmisión
de señales de audio. En el fondo, se trata de un tipo particular de fichero
[RIFF](https://en.wikipedia.org/wiki/Resource_Interchange_File_Format) (*Resource
Interchange File Format*), utilizado no sólo para señales de audio sino también para señales de
otros tipos, como las imágenes estáticas o en movimiento, o secuencias MIDI (aunque, en el caso
del MIDI, con pequeñas diferencias que los hacen incompatibles).

La base de los ficheros RIFF es el uso de *cachos* (*chunks*, en inglés). Cada cacho,
o subcacho, está encabezado por una cadena de cuatro caracteres ASCII, que indica el tipo del cacho,
seguido por un entero sin signo de cuatro bytes, que indica el tamaño en bytes de lo que queda de
cacho sin contar la cadena inicial y el propio tamaño. A continuación, y en función del tipo de
cacho, se colocan los datos que lo forman.

Todo fichero RIFF incluye un primer cacho que lo identifica como tal y que empieza por la cadena
`'RIFF'`. A continuación, después del tamaño del cacho y en otra cadena de cuatro caracteres,
se indica el tipo concreto de información que contiene el fichero. En el caso concreto de los
ficheros de audio WAVE, esta cadena es igual a `'WAVE'`, y el cacho debe contener dos
*subcachos*: el primero, de nombre `'fmt '`, proporciona la información de cómo está
codificada la señal. Por ejemplo, si es PCM lineal, ADPCM, etc., o si es monofónica o estéreo. El
segundo subcacho, de nombre `'data'`, incluye las muestras de la señal.

Dispone de una descripción detallada del formato WAVE en la página
[WAVE PCM soundfile format](http://soundfile.sapp.org/doc/WaveFormat/) de Soundfile.

## Audio estéreo

La mayor parte de los animales, incluidos los del género *homo sapiens sapiens* sanos y completos,
están dotados de dos órganos que actúan como transductores acústico-sensoriales (es decir, tienen dos
*oídos*). Esta duplicidad orgánica permite al bicho, entre otras cosas, determinar la dirección de
origen del sonido. En el caso de la señal de música, además, la duplicidad proporciona una sensación
de *amplitud espacial*, de realismo y de confort acústico.

En un principio, los equipos de reproducción de audio no tenían en cuenta estos efectos y sólo permitían
almacenar y reproducir una única señal para los dos oídos. Es el llamado *sonido monofónico* o
*monoaural*. Una alternativa al sonido monofónico es el *estereofónico* o, simplemente, *estéreo*. En
él, se usan dos señales independientes, destinadas a ser reproducidas a ambos lados del oyente: los
llamados *canal izquierdo* (**L**) y *derecho* (**R**).

Aunque los primeros experimentos con sonido estereofónico datan de finales del siglo XIX, los primeros
equipos y grabaciones de este tipo no se popularizaron hasta los años 1950 y 1960. En aquel tiempo, la
gestión de los dos canales era muy rudimentaria. Por ejemplo, los instrumentos se repartían entre los
dos canales, con unos sonando exclusivamente a la izquierda y el resto a la derecha. Es el caso de las
primeras grabaciones en estéreo de los Beatles: las versiones en alemán de los singles *She loves you*
y *I want to hold your hand*. Así, en esta última (de la que dispone de un fichero en Atenea con sus
primeros treinta segundos, [Komm, gib mir deine Hand](wav/komm.wav)), la mayor parte de los instrumentos
suenan por el canal derecho, mientras que las voces y las características palmas lo hacen por el izquierdo.

Un problema habitual en los primeros años del sonido estereofónico, y aún vigente hoy en día, es que no
todos los equipos son capaces de reproducir los dos canales por separado. La solución comúnmente
adoptada consiste en no almacenar cada canal por separado, sino en la forma semisuma, $(L+R)/2$, y
semidiferencia, $(L-R)/2$, y de tal modo que los equipos monofónicos sólo accedan a la primera de ellas.
De este modo, estos equipos pueden reproducir una señal completa, formada por la suma de los dos
canales, y los estereofónicos pueden reconstruir los dos canales estéreo.

Por ejemplo, en la radio FM estéreo, la señal, de ancho de banda 15 kHz, se transmite del modo siguiente:

- En banda base, $0\le f\le 15$ kHz, se transmite la suma de los dos canales, $L+R$. Esta es la señal
  que son capaces de reproducir los equipos monofónicos.

- La señal diferencia, $L-R$, se transmite modulada en amplitud con una frecuencia de portadora
  $f_m = 38$ kHz.

  - Por tanto, ocupa la banda $23 \mathrm{kHz}\le f\le 53 \mathrm{kHz}$, que sólo es accedida por los
    equipos estéreo, y, en el caso de colarse en un reproductor monofónico, ocupa la banda no audible.

- También se emite una sinusoide de $19 \mathrm{kHz}$, denominada *señal piloto*, que se usa para
  demodular síncronamente la señal diferencia.

- Finalmente, la señal de audio estéreo puede acompañarse de otras señales de señalización y servicio en
  frecuencias entre $55.35 \mathrm{kHz}$ y $94 \mathrm{kHz}$.

En los discos fonográficos, la semisuma de las señales está grabada del mismo modo que se haría en una
grabación monofónica, es decir, en la profundidad del surco; mientras que la semidiferencia se graba en el
desplazamiento a izquierda y derecha de la aguja. El resultado es que un reproductor mono, que sólo atiende
a la profundidad del surco, reproduce casi correctamente la señal monofónica, mientras que un reproductor
estéreo es capaz de separar los dos canales. Es posible que algo de la información de la semisuma se cuele
en el reproductor mono, pero, como su amplitud es muy pequeña, se manifestará como un ruido muy débil,
apenas perceptible.

En general, todos estos sistemas se basan en garantizar que el reproductor mono recibe correctamente la
semisuma de canales y que, si algo de la semidiferencia se cuela en la reproducción, sea en forma de un
ruido inaudible.

## Tareas a realizar

Escriba el fichero `estereo.py` que incluirá las funciones que permitirán el manejo de los canales de una
señal estéreo y su codificación/decodificación para compatibilizar ésta con sistemas monofónicos.


### Manejo de los canales de una señal estéreo

En un fichero WAVE estéreo con señales de 16 bits, cada muestra de cada canal se codifica con un entero de
dos bytes. La señal se almacena en el *cacho* `'data'` alternando, para cada muestra de $x[n]$, el valor
del canal izquierdo y el derecho:

<img src="img/est%C3%A9reo.png" width="380px">

#### Función `estereo2mono(ficEste, ficMono, canal=2)`

La función lee el fichero `ficEste`, que debe contener una señal estéreo, y escribe el fichero `ficMono`,
con una señal monofónica. El tipo concreto de señal que se almacenará en `ficMono` depende del argumento
`canal`:

- `canal=0`: Se almacena el canal izquierdo $L$.
- `canal=1`: Se almacena el canal derecho $R$.
- `canal=2`: Se almacena la semisuma $(L+R)/2$. Ha de ser la opción por defecto.
- `canal=3`: Se almacena la semidiferencia $(L-R)/2$.

#### Función `mono2estereo(ficIzq, ficDer, ficEste)`

Lee los ficheros `ficIzq` y `ficDer`, que contienen las señales monofónicas correspondientes a los canales
izquierdo y derecho, respectivamente, y construye con ellas una señal estéreo que almacena en el fichero
`ficEste`.

### Codificación estéreo usando los bits menos significativos

En la línea de los sistemas usados para codificar la información estéreo en señales de radio FM o en los
surcos de los discos fonográficos, podemos usar enteros de 32 bits para almacenar los dos canales de 16 bits:

- En los 16 bits más significativos se almacena la semisuma de los dos canales.

- En los 16 bits menos significativos se almacena la semidiferencia.

Los sistemas monofónicos sólo son capaces de manejar la señal de 32 bits. Esta señal es prácticamente
idéntica a la señal semisuma, ya que la semisuma ocupa los 16 bits más significativos. La señal
semidiferencia aparece como un ruido añadido a la señal, pero, como su amplitud es $2^{16}$ veces más
pequeña, será prácticamente inaudible (la relación señal a ruido es del orden de 90 dB).

Los sistemas estéreo son capaces de aislar las dos partes de la señal y, con ellas, reconstruir los dos
canales izquierdo y derecho.

<img src="img/est%C3%A9reo_cod.png" width="510px">

#### Función `codEstereo(ficEste, ficCod)`

Lee el fichero `ficEste`, que contiene una señal estéreo codificada con PCM lineal de 16 bits, y
construye con ellas una señal codificada con 32 bits que permita su reproducción tanto por sistemas
monofónicos como por sistemas estéreo preparados para ello.

#### Función `decEstereo(ficCod, ficEste)`

Lee el fichero `ficCod` con una señal monofónica de 32 bits en la que los 16 bits más significativos
contienen la semisuma de los dos canales de una señal estéreo y los 16 bits menos significativos la
semidiferencia, y escribe el fichero `ficEste` con los dos canales por separado en el formato de los
ficheros WAVE estéreo.

### Entrega

#### Fichero `estereo.py`

- El fichero debe incluir una cadena de documentación que incluirá el nombre del alumno y una descripción
  del contenido del fichero.

- Es muy recomendable escribir, además, sendas funciones que *empaqueten* y *desempaqueten* las cabeceras
  de los ficheros WAVE a partir de los datos contenidos en ellas.

- Aparte de `struct`, no se puede importar o usar ningún módulo externo.

- Se deben evitar los bucles. Se valorará el uso, cuando sea necesario, de *comprensiones*.

- Los ficheros se deben abrir y cerrar usando gestores de contexto.

- Las funciones deberán comprobar que los ficheros de entrada tienen el formato correcto y, en caso
  contrario, elevar la excepción correspondiente.

- Los ficheros resultantes deben ser reproducibles correctamente usando cualquier reproductor estándar;
  por ejemplo, el Windows Media Player o similar. Es probable, muy probable, que tenga que modificar los
  datos de las cabeceras de los ficheros para conseguirlo.

- Se valorará lo pythónico de la solución; en concreto, su claridad y sencillez, y el uso de los estándares
  marcados por PEP-ocho.

#### Comprobación del funcionamiento

Es responsabilidad del alumno comprobar que las distintas funciones realizan su cometido de manera correcta.
Para ello, se recomienda usar la canción [Komm, gib mir deine Hand](wav/komm.wav), suminstrada al efecto.
De todos modos, recuerde que, aunque sea en alemán, se trata de los Beatles, así que procure no destrozar
innecesariamente la canción.

#### Código desarrollado

Inserte a continuación el código de los métodos desarrollados en esta tarea, usando los comandos necesarios
para que se realice el realce sintáctico en Python del mismo (no vale insertar una imagen o una captura de
pantalla, debe hacerse en formato *markdown*).

##### Código de `estereo2mono()`
```python
def estereo2mono(ficEste, ficMono, canal = 2):

    #pasamos de archivo a buffer de datos
    with open(f'wav/{ficEste}', 'rb') as f:
        data = f.read()

    #bloque extracción cabecera
    
    #ChunkID ('RIFF')
    chunkID = st.unpack_from('4s', data, 0)
    #ChunkSize
    chunkSize = st.unpack_from('<i', data, 4)
    #Format ('WAVE')
    Format = st.unpack_from('4s', data, 8)
    
    #Subchunk1 ID ('fmt')
    subchuunk1ID = st.unpack_from('4s', data, 12)
    #Subchunk1Size (16 for PCM)
    Subchunk1Size = st.unpack_from('<i', data, 16)
    #AudioFormat
    Audioformat = st.unpack_from('<H', data, 20)
    #NumChannels
    numchannels = st.unpack_from('<H', data, 22)
    #SampleRate
    samplerate = st.unpack_from('<i', data, 24)
    #ByteRate
    byterate = st.unpack_from('<i', data, 28)
    #BlackAlign
    blockalign = st.unpack_from('<H', data, 32)
    #BitsPerSample
    bps = st.unpack_from('<H', data, 34)
    
    #Subchunk2ID
    subchunk2ID = st.unpack_from('4s', data, 36)
    #Subchunk2Size
    subchunk2size = st.unpack_from('<i', data, 40)

    #para saber de qué manera extraer la información de audio según su bps
    if bps[0] == 8:
        bps = 8
        lec = 'B'
    elif bps[0] == 16:
        bps = 16
        lec = 'h'
    elif bps[0] == 32:
        bps = 32
        lec = 'i'
    else:
        raise ValueError('Formato de bits no soportado')

    #extraemos información del audio y la pasamos a una tubla i luego lo pasamos por un bucle
    #para que sea una lista que podamos operar fácilmente
    Data = st.iter_unpack(f'<{lec}', data[44:])
    Data = [d[0] for d in Data]

    #declaración variable de control y lista de datos final
    valor = 0
    NC=[]
    if canal == 0:
        for dato in Data:
            if (valor%2) == 0:
                NC.append(dato)
            valor+=1
    elif canal == 1:
        for dato in Data:
            if (valor%2) != 0:
                NC.append(dato)
            valor+=1
    elif canal == 3:
        count=0
        for dato in Data:
            if count == 0:
                value = dato
                count+=1
            elif count == 1:
                value = (value - dato)//2
                NC.append(value)
                count = 0
    else:
        count=0
        for dato in Data:
            if count == 0:
                value = dato
                count+=1
            elif count == 1:
                value = (value + dato)//2
                NC.append(value)
                count = 0

    longitudNC = len(NC)
    subchunk2size = longitudNC * (bps // 8)
    chunkSize = 36 + subchunk2size

    numchannels = 1
    blockalign = numchannels * (bps // 8)
    byterate = samplerate[0] * blockalign
    
    formatototal = f'<4si4s4sihhiihh4si{longitudNC}{lec}'
    buffer = st.pack(formatototal, chunkID[0], chunkSize, Format[0], subchuunk1ID[0], Subchunk1Size[0], Audioformat[0], numchannels, samplerate[0], byterate[0]//2, blockalign, bps, subchunk2ID[0], subchunk2size, *NC)
    
    with open(ficMono, 'wb') as f:
        f.write(buffer)

```

##### Código de `mono2estereo()`
```python
def mono2estereo(ficIzq, ficDer, ficEste):

    with open(ficIzq, 'rb') as fI:
        dataL = fI.read()
    with open(ficDer, 'rb') as fD:
        dataR = fD.read()

    #bloque extracción cabecera
    chunkID = st.unpack_from('4s', dataL, 0)
    chunkSize = st.unpack_from('<i', dataL, 4)
    Format = st.unpack_from('4s', dataL, 8)
    
    subchuunk1ID = st.unpack_from('4s', dataL, 12)
    Subchunk1Size = st.unpack_from('<i', dataL, 16)
    Audioformat = st.unpack_from('<H', dataL, 20)
    numchannels = st.unpack_from('<H', dataL, 22)
    samplerate = st.unpack_from('<i', dataL, 24)
    byterate = st.unpack_from('<i', dataL, 28)
    blockalign = st.unpack_from('<H', dataL, 32)
    bps = st.unpack_from('<H', dataL, 34)
    
    subchunk2ID = st.unpack_from('4s', dataL, 36)
    subchunk2size = st.unpack_from('<i', dataL, 40)

    #Data
    if bps[0] == 8:
        bps = 8
        lec = 'B'
    elif bps[0] == 16:
        bps = 16
        lec = 'h'
    elif bps[0] == 32:
        bps = 32
        lec = 'i'
    else:
        raise ValueError('Formato de bits no soportado')
        
    Data_L = st.iter_unpack(f'<{lec}', dataL[44:])
    Data_L = [d[0] for d in Data_L]

    Data_R = st.iter_unpack(f'<{lec}', dataR[44:])
    Data_R = [d[0] for d in Data_R]
    
    #declaración lista de datos final
    NC = []
    #bucle rellenar de forma correcta el audio
    for i in range(len(Data_R)):
            NC.append(Data_L[i])
            NC.append(Data_R[i])

    #ajuste nuevas variables
    longitudNC = len(NC)
    subchunk2size = longitudNC * (bps // 8)
    chunkSize = 36 + subchunk2size

    #formato de datos a añadir con el buffer
    formatototal = f'<4si4s4sihhiihh4si{longitudNC}{lec}'
    buffer = st.pack(formatototal, chunkID[0], chunkSize, Format[0], subchuunk1ID[0], Subchunk1Size[0], Audioformat[0], 2, samplerate[0], byterate[0]*2, blockalign[0]*2, bps, subchunk2ID[0], subchunk2size, *NC)
    
    #escritura fixero salida(ficEste)
    with open(ficEste, 'wb') as f:
        f.write(buffer)
```

##### Código de `codEstereo()`
```python
def codEstereo(ficEste, ficCod):

    with open(ficEste, 'rb') as f:
        data = f.read()
        
    #bloque extracción cabecera
    chunkID = st.unpack_from('4s', data, 0)
    chunkSize = st.unpack_from('<i', data, 4)
    Format = st.unpack_from('4s', data, 8)
    
    subchuunk1ID = st.unpack_from('4s', data, 12)
    Subchunk1Size = st.unpack_from('<i', data, 16)
    Audioformat = st.unpack_from('<H', data, 20)
    numchannels = st.unpack_from('<H', data, 22)
    samplerate = st.unpack_from('<i', data, 24)
    byterate = st.unpack_from('<i', data, 28)
    blockalign = st.unpack_from('<H', data, 32)
    bps = st.unpack_from('<H', data, 34)
    
    subchunk2ID = st.unpack_from('4s', data, 36)
    subchunk2size = st.unpack_from('<i', data, 40)
    
    if numchannels[0] != 2 or bps[0] != 16 or Audioformat[0] != 1:
        raise ValueError('La señal debe ser estéreo codificada en PCM Lineal de 16 bits')

        #Data
    if bps[0] == 8:
        bps = 8
        lec = 'B'
    elif bps[0] == 16:
        bps = 16
        lec = 'h'
    elif bps[0] == 32:
        bps = 32
        lec = 'i'
    else:
        raise ValueError('Formato de bits no soportado')

    
    #extracción datos de audio en una tupla y luego a lista
    Data = st.iter_unpack(f'<{lec}', data[44:])
    Data = [d[0] for d in Data]
    NC = []

    #bucle formación vector de datos de salida
    for i in range(0, len(Data), 2):
        L = Data[i]
        R = Data[i+1]
        semisuma = (L + R) // 2
        semidiferencia = (L - R) // 2
        muestra_32 = (semisuma << 16) | (semidiferencia & 0xFFFF)
        NC.append(muestra_32)

    #ajuste variables para fixero salida
    longitudNC = len(NC)
    
    bps_cod = 32
    lec_cod = 'i'        

    numchannels = 1
    blockalign = numchannels * (bps_cod // 8)
    byterate = samplerate[0] * blockalign
    subchunk2size = longitudNC * 4
    chunkSize = 36 + subchunk2size

    #declaración valores para variable buffer (datos)
    formatototal = f'<4si4s4sihhiihh4si{longitudNC}{lec_cod}'
    buffer = st.pack(formatototal, chunkID[0], chunkSize, Format[0], subchuunk1ID[0], Subchunk1Size[0], Audioformat[0], numchannels, samplerate[0], byterate[0], blockalign[0], bps_cod, subchunk2ID[0], subchunk2size, *NC)
    #escritura fixero salida(ficCod)
    with open(ficCod, 'wb') as f:
        f.write(buffer)
```

##### Código de `decEstereo()`
```python
def decEstereo(ficCod, ficEste):

    #abirmos documento
    with open(ficCod, 'rb') as f:
        data = f.read()

    #bloque extracción cabecera
    chunkID = st.unpack_from('4s', data, 0)
    chunkSize = st.unpack_from('<i', data, 4)
    Format = st.unpack_from('4s', data, 8)
    
    subchuunk1ID = st.unpack_from('4s', data, 12)
    Subchunk1Size = st.unpack_from('<i', data, 16)
    Audioformat = st.unpack_from('<H', data, 20)
    numchannels = st.unpack_from('<H', data, 22)
    samplerate = st.unpack_from('<i', data, 24)
    byterate = st.unpack_from('<i', data, 28)
    blockalign = st.unpack_from('<H', data, 32)
    bps = st.unpack_from('<H', data, 34)
    
    subchunk2ID = st.unpack_from('4s', data, 36)
    subchunk2size = st.unpack_from('<i', data, 40)

    #bloque verifiación arxivo cumple con los requisitos
    if numchannels[0] != 1 or bps[0] != 32:
        raise ValueError('La señal debe ser monofónica de 32 bits')

        #Data
    if bps[0] == 8:
        bps = 8
        lec = 'B'
    elif bps[0] == 16:
        bps = 16
        lec = 'h'
    elif bps[0] == 32:
        bps = 32
        lec = 'i'
    else:
        raise ValueError('Formato de bits no soportado')

    #extracción datos de audio en una tupla y luego a lista
    Data = st.iter_unpack(f'<{lec}', data[44:])
    Data = [d[0] for d in Data]
    #declaración lista datos audio final
    NC = []

    #bucle obtención canales L y R
    for i in range(len(Data)):
        m = (Data[i] >> 16) & 0xFFFF
        if m & 0x8000:
            m -= 0x10000
        s = Data[i] & 0xFFFF
        if s & 0x8000:
            s -= 0x10000
            
        l = m + s
        r = m - s
        
        l = max(-32768, min(32767, l))
        r = max(-32768, min(32767, r))
        
        NC.append(l)
        NC.append(r)

    #ajuste de datos para nuevo fixero
    bps = 16
    lec = 'h'
    numchannels = 2
    longitudNC = len(NC)
    blockalign = numchannels * (bps // 8)
    byterate = samplerate[0] * blockalign
    subchunk2size = len(NC) * 2
    chunkSize = 36 + subchunk2size

    
    formatototal = f'<4si4s4sihhiihh4si{longitudNC}{lec}'
    buffer = st.pack(formatototal, chunkID[0], chunkSize, Format[0], subchuunk1ID[0], Subchunk1Size[0], Audioformat[0], numchannels, samplerate[0], byterate, blockalign, bps, subchunk2ID[0], subchunk2size, *NC)
    #escritura fixero salida(ficEste)
    with open(ficEste, 'wb') as f:
        f.write(buffer)
```

#### Subida del resultado al repositorio GitHub y *pull-request*

La entrega se formalizará mediante *pull request* al repositorio de la tarea.

El fichero `README.md` deberá respetar las reglas de los ficheros Markdown y visualizarse correctamente en
el repositorio, incluyendo el realce sintáctico del código fuente insertado.
