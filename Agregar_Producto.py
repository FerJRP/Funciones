def AgregarProducto(nombre, marca , precio):
    producto = f'{nombre} {marca} ${precio}'
    print(f'se agregadp {producto} al inventario')
    
AgregarProducto('Teclado', 'Microsoft', 22500)
AgregarProducto('Mouse', 'HP', 15900)
AgregarProducto('Monitor', 'Asus', 185000)
