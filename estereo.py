'''
Alumno: Edgar Milián Marín
Fichero que incluirá las funciones que permitirán el manejo de los canales de una señal estéreo y
su codificación/decodificación para compatibilizar ésta con sistemas monofónicos.
'''

'Libreria a utilizar en todas las funciones'
import struct as st

''' funcion estereo2mono(ficEste, ficMono, canal=2)
- `canal=0`: Se almacena el canal izquierdo $L$.
- `canal=1`: Se almacena el canal derecho $R$.
- `canal=2`: Se almacena la semisuma $(L+R)/2$. Ha de ser la opción por defecto.
- `canal=3`: Se almacena la semidiferencia $(L-R)/2$.
'''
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


'''
def mono2estereo(ficIzq, ficDer, ficEste):
Lee los ficheros ficIzq y ficDer, que contienen las señales monofónicas
correspondientes a los canales izquierdo y derecho, respectivamente, y 
construye con ellas una señal estéreo que almacena en el fichero ficEste.
'''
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


    #Codificación estéreo usando los bits menos significativos
'''
Función codEstereo(ficEste, ficCod)
Lee el fichero ficEste, que contiene una señal estéreo codificada con PCM lineal de 16 bits, y
construye con ellas una señal codificada con 32 bits que permita su reproducción tanto por
sistemas monofónicos como por sistemas estéreo preparados para ello.
'''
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


'''
Función decEstereo(ficCod, ficEste)
Lee el fichero ficCod con una señal monofónica de 32 bits en la que los 16 bits
más significativos contienen la semisuma de los dos canales de una señal estéreo
y los 16 bits menos significativos la semidiferencia, y escribe el fichero ficEste
con los dos canales por separado en el formato de los ficheros WAVE estéreo.
'''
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




    