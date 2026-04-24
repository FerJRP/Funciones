"""
    son funciones que aceptan uno o mas 
    parametros como entrada
"""

def saludar(nombre, apellido):
    print('---------------------------')
    print(f'Buenas tardes {nombre} - {apellido}')
    
#llamamos a la funcion

    """
       cuando llamamos a la funcion pasamos argumentos(valores)
       que vienen de las variables y estos se asignan a los parametros
    """
nombre= input('Ingrese su nombre: ')
apellido= input('Ingrese su apellido: ')
saludar(nombre, apellido)