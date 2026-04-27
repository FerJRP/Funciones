
def pagar(producto, cantidad, precio, forma_pago):
    total_pago= int(precio) + int(cantidad)
    print(f'{producto} --- ${precio} x {cantidad}= ${total_pago}')
    print(f'forma de pago: {forma_pago}')
    
pagar('coca-cola 3 lts', 2, 2000, 'efectivo')