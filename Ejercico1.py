""" Desarrolle un script  que a través de una función una cadena de caracteres y
    muestre como resultado dos cadenas, una que contenga solo las vocales y otra
    solo las consonantes: 
"""

def separarvocalesconsonantes(cadena_texto):
    #inicializar variables tipo string vacio
    vocales = ''
    consonantes = ''
    
    for i in cadena_texto:
        if i in 'aeiou':
            vocales = vocales + i
        else:
            consonantes = consonantes + i
    return vocales, consonantes

palabra = input('Ingrese una palabra y luego presione enter: ')
resultado_vocales, resultado_consonante = separarvocalesconsonantes(palabra)
print('Vocales:', resultado_vocales)
print('Consonantes:', resultado_consonante)