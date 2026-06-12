def es_primo(nro):
    """Devuelve True si nro es primo, False en caso contrario."""
    if type(nro) != int:
        return None
    es_primo = True
    for i in range(2, nro):
        if nro % i == 0:
            es_primo = False
            break
    return es_primo


def valor_modal(lista, menor=True):
    """
    Devuelve una tupla (moda, repeticiones) con el valor que mas se repite
    en la lista y cuantas veces lo hace.
    Si menor es True, ante empate devuelve el menor; si es False, el mayor.
    Retorna None si la lista esta vacia.
    """
    lista_unicos = []
    lista_repeticiones = []
    if len(lista) == 0:
        return None
    lista_ordenada = sorted(lista) if menor else sorted(lista, reverse=True)
    for elemento in lista_ordenada:
        if elemento in lista_unicos:
            i = lista_unicos.index(elemento)
            lista_repeticiones[i] += 1
        else:
            lista_unicos.append(elemento)
            lista_repeticiones.append(1)
    moda = lista_unicos[0]
    maximo = lista_repeticiones[0]
    for i, elemento in enumerate(lista_unicos):
        if lista_repeticiones[i] > maximo:
            moda = lista_unicos[i]
            maximo = lista_repeticiones[i]
    return moda, maximo


def conversion_grados(valor, origen, destino):
    """
    Convierte un valor de temperatura entre celsius, farenheit y kelvin.
    Retorna el valor convertido o None si los parametros son incorrectos.
    """
    parametros_validos = ['celsius', 'farenheit', 'kelvin']
    if origen not in parametros_validos or destino not in parametros_validos:
        return None
    if origen == destino:
        return valor
    # Normalizar a celsius primero
    if origen == 'celsius':
        celsius = valor
    elif origen == 'farenheit':
        celsius = (valor - 32) * 5 / 9
    else:
        celsius = valor - 273.15
    # Convertir de celsius al destino
    if destino == 'celsius':
        return celsius
    elif destino == 'farenheit':
        return (celsius * 9 / 5) + 32
    else:
        return celsius + 273.15


def factorial(numero):
    """
    Devuelve el factorial del numero pasado como parametro.
    Retorna None si no es entero o es menor que 1.
    """
    if type(numero) != int:
        return None
    if numero < 1:
        return None
    resultado = 1
    while numero > 1:
        resultado = resultado * numero
        numero -= 1
    return resultado
