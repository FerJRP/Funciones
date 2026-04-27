""" 
son argumetons que pasan a un funcion en cualquier orden
"""
def pagar(producto, cantidad, precio, forma_pago):
    total_pago= int(precio) + int(cantidad)
    print(f'El usuario lleva {producto} --- ${precio} x {cantidad}= ${total_pago}')
    print(f'Forma de pago: {forma_pago}')
    
    
pagar(cantidad=2,producto='Coca cola 3 Lts',precio = 2800,forma_pago='efectivo')
