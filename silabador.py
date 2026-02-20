import re

ER2Nuclear = (r"(?i)(?P<R6>[iu][aeoáéó][iu]|[iu][aeoáéó][y]$)|"
r"(?P<R5A1>[aeoáéó][iu]|[aeoáéó][h][iu])|"
r"(?P<R5A2>[iu][aeoáéó]|[iu][h][aeoáéó])|"
r"(?P<R5A3>[i][u]|[u][i]|[í][u]|[u][í]|[i][ú]|[ú][i]|[i][ü]|[ü][i]|[i][h][u]|[u][h][i]|[í][h][u]|[u][h][í]|[i][h][ú]|[ú][h][i]|[i][h][ü]|[ü][h][i])|"
r"(?P<R5B1>[aeo][íú]|[íú][aeo]|[aeo][h][íú]|[íú][h][aeo])|"
r"(?P<R5B2>[aá][aá]|[aá][h][aá]|[eé][eé]|[eé][h][eé]|[ií][ií]|[ií][h][ií]|[oó][oó]|[oó][h][oó]|[uú][uú]|[uú][h][uú])|"
r"(?P<R5B3>[aá][eéoó]|[eé][aáoó]|[oó][aáeé]|[aá][h][eéoó]|[eé][h][aáoó]|[oó][h][aáeé])|"
r"(?P<R4>[aeiouáéíóúü]([bdnmlr][s]|[s][t])[pcbgf][rl][aeiouáéíóúü])|"
r"(?P<R3B>[aeiouáéíóúü][bdnmlr][s][bcdfghjklmnñpqrstvwxyz][aeiouáéíóúü])|"
r"(?P<R3C>[aeiouáéíóúü][s][t][bcdfghjklmnñpqrstvwxyz][aeiouáéíóúü])|"
r"(?P<R3A>[aeiouáéíóúü][bcdfghjklmnñpqrstvwxyz][bcdfghjklmnñpqrstvwxyz][bcdfghjklmnñpqrstvwxyz][aeiouáéíóúü])|"
r"(?P<R2A>[aeioduáéíóúü][pcbgf][rl][aeiouáéíóúü])|"
r"(?P<R2B>[aeiouáéíóúü][dt][r][aeiouáéíóúü])|"
r"(?P<R1>[aeiouáéíóúü](ch|ll|rr|[bcdfghjklmnñpqrstvwxyz])[aeiouáéíóúü])|"
r"(?P<R2C>[aeiouáéíóúü][bcdfghjklmnñpqrstvwxyz][bcdfghjklmnñpqrstvwxyz][aeiouáéíóúü])"

)


pat2Nucleos = re.compile(ER2Nuclear)

def cortar(cadena):
    cortes = [0]
    pos = 0

    res = pat2Nucleos.search(cadena, pos)
    while res:
        if  res.group('R1'):
            corte = res.start() + 1 
            cortes.append(corte)
        elif res.group('R2A'):
            corte = res.start() + 1
            cortes.append(corte)
        elif res.group('R2B'):
            corte = res.start() + 1
            cortes.append(corte)
        elif res.group('R2C'):
            corte = res.start() + 2
            cortes.append(corte)
        elif res.group('R3A'):
            corte = res.start() + 2
            cortes.append(corte)
        elif res.group('R3B'):
            corte = res.start() + 3
            cortes.append(corte)
        elif res.group('R3C'):
            corte = res.start() + 3
            cortes.append(corte)
        elif res.group('R4'):
            corte = res.start() + 3
            cortes.append(corte)
        elif res.group('R5B1') or res.group('R5B2') or res.group('R5B3'):
            corte = res.start() + 1
            cortes.append(corte) 

        pos = res.end() - 1
        res = pat2Nucleos.search(cadena,pos)
    return cortes

def silabador(palabra):
    cortes = cortar(palabra)
    silabas = []
    if len(cortes) == 1: 
       silabas.append(palabra)
    else: 
        for i in range(len(cortes)-1):
            inicio = cortes[i]
            final = cortes[i + 1] 
            sil = palabra[inicio:final]
            silabas.append(sil)
            if i == len(cortes)-2:
                sil = palabra[final:]
                silabas.append(sil)

    return silabas







