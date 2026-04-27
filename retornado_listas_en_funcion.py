def calcularprecio(precio, forma_pago='Efectivo', cantidad=1):
    total_pago=int(precio)*int(cantidad)
    if forma_pago=='Credito':
        descuento=0.1*total_pago
    else:
        descuento=0
    total_pagar=total_pago-descuento
    #retorna o devolver una lista con toda la informacion
    return[total_pago,descuento,total_pagar]  
 
#llamar a la funcion con argumentos mixtos que retorna una lista
pagar=calcularprecio(25000, forma_pago='Credito', cantidad=2)

#utilizar el valor retornado de la funcion
print(f'Total sin descuento ${pagar[0]} - Descuento ${pagar[1]} - Total a pagar = ${pagar[2]}')
