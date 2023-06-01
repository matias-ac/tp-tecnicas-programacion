monto_compra = int(input('Ingrese el monto de la compra: '))
descuento = (monto_compra * (0.15))
precio_total = monto_compra - descuento
print ('El monto total con descuento es de: ' + str(precio_total))