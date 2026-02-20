import re

ER1Nuclear = (r"(?i)(?P<R1>[áéíóú])|"
r"(?P<R2>[aeiousn]$)|"
r"(?P<R3>[bcdfghjklmpqrtvwxyz]$)"
)

ER3Nuclear = r"(?i)(?P<R1>[iu][aeoáéó][iu]|[iu][aeoáéó][y])|(?P<R2>[aeo][iu])|(?P<R3>[iuü][aeo])|(?P<R4>[iu][iu])"
pat1Nucleos = re.compile(ER1Nuclear)
pat3Nucleos = re.compile(ER3Nuclear)

def entonacion(lista_silabas):
    lista_solucion = []
    detectado = False
    if len(lista_silabas) == 1: 
        silaba = lista_silabas[0]
        res2 = pat3Nucleos.search(silaba)
        if res2:
            posicion = int(vocal_tonica(res2))
            silaba = silaba[:posicion] + silaba[posicion].upper() + silaba[posicion+1:]
        else:
            for i in range(len(silaba)):
                if silaba[i] in ('a', 'e', 'i', 'o', 'u'):
                    silaba = silaba[:i] + silaba[i].upper() + silaba[i+1:]
        lista_solucion.append(silaba)
                    
    else: 
        for silaba in lista_silabas:
            res = pat1Nucleos.search(silaba)

            if res and not detectado:
                if  res.group('R1'):
                    posicion = res.start()
                    silaba = normalize(silaba)
                    silaba = silaba[:posicion] + silaba[posicion].upper() + silaba[posicion+1:]
                    detectado = True
                elif res.group('R2') and silaba == lista_silabas[-1]:
                    silaba1 = lista_solucion.pop()
                    res2=pat3Nucleos.search(silaba1)
                    if res2:
                        posicion = int(vocal_tonica(res2))
                        silaba1 = silaba1[:posicion] + silaba1[posicion].upper() + silaba1[posicion+1:]
                    else:
                        for i in range(len(silaba1)):
                            if silaba1[i] in ('a', 'e', 'i', 'o', 'u'):
                                silaba1 = silaba1[:i] + silaba1[i].upper() + silaba1[i+1:]
                                break
                    lista_solucion.append(silaba1)
                    detectado = True
                elif res.group('R3') and silaba == lista_silabas[-1]:
                    res2=pat3Nucleos.search(silaba)
                    if res2:
                        posicion = int(vocal_tonica(res2))
                        silaba = silaba[:posicion] + silaba[posicion].upper() + silaba[posicion+1:]
                    else:
                        for i in range(len(silaba)):
                            if silaba[i] in ('a', 'e', 'i', 'o', 'u'):
                                silaba = silaba[:i] + silaba[i].upper() + silaba[i+1:]
                                break
                    detectado = True
            lista_solucion.append(silaba)
    return lista_solucion

                

def vocal_tonica(res2):
        if res2.group('R1'):
            return res2.start() + 1
        elif res2.group('R2'):
            return res2.start()
        elif res2.group('R3'):
            return res2.start() + 1
        elif res2.group('R4'):
            return res2.start() + 1

def normalize(s):
    replacements = (
        ("á", "a"),
        ("é", "e"),
        ("í", "i"),
        ("ó", "o"),
        ("ú", "u"),
    )
    for a, b in replacements:
        s = s.replace(a, b).replace(a.upper(), b.upper())
    return s