import market
def main():
    while True:
        market.mostrar_opciones()
        opcion = market.solicitar_opcion():
        if opcion == 1:
            market.mostrar_productos(lista_de_productos)
        elif opcion == 2:
            print("--Buscar servidor---")
            busqueda =input("ingrese el nombre del producto")
            posicion = market.localizar_producto(lista_de_productos,nombre_buscar)

        elif opcion ==3:
            market.mostrar_productos(lista_de_productos)
        elif opcion == 4:
            market.agregar_producto()
        elif opcion == 5:
            print("eliminar producto")
            eliminar = input("Ingrese el nombre del producto a eliminar")
            posicion = market.localizar_producto(lista_de_productos,eliminar)
            if posicion != 1:
                coleccion_de_productos.pop(posicion)
        elif opcion ==6 :
            print("saliendo del sistema......")
            break

if __name__ == "__main__":
    main