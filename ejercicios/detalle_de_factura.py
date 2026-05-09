
def main():


    producto1 = 43.99
    producto2 = 30.00

    total_bruto = producto1 + producto2
    impuesto = 0.19 
    total_neto= total_bruto * impuesto


    factura = f"La factura Productos de oficina tiene un total bruto de {total_bruto}, con un impuesto de {impuesto} y el monto después de impuesto es de {total_neto}"
    print(factura)


if __name__ == "__main__" :
    main() 