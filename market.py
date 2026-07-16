def mostar_opciones():
    print("===========Menu principal =========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

def solicitar_opcion():
    try:
        opcion = int(input("Seleccione una opcion: "))
        return opcion
    except ValueError:
        return -1
def validar_codigo(codigo):
    return len(codigo.strip())
def vilidar_nombre(nombre):
    return len(nombre.strip())>0
def validar_categoria(categoria):
    return len(categoria.strip())
def validar_marca(marca):
    return len(marca.strip())
def validar_peso(peso):
    try:
        valor = float(peso)
        return  valor < 0.0
    except ValueError:
        return False
def validar_importado(importado):
    return importado if True == "s"or "S" else False == "n" or "N"
def validar_cachorro(cachorro):
    return cachorro if True == "s"or "S" else False == "n" or "N"
def validar_precio(precio):
    try:
        valor = int(precio)
        return valor <0 
    except ValueError:
        return False
def validar_unidad(unidad):
    try:
        valor = int(unidad)
        return valor <0 
    except ValueError:
        return False
def agregar_producto(lista_de_productos):
    print("\n -----agregar producto---")
    cod = input("Ingrese el código del producto:")
    nom = input("Ingrese el nombre del producto:")
    cat = input("Ingrese la categoria del producto:")
    mar = input("Ingrese la marca del producto:")
    pes = input("Ingrese la marca del producto:")
    imp = input("¿Es importado?(s/n):")
    cah = input("¿Es para cachorro?(s/n):")
    pre = input("Ingrese el pecio:")
    uni = input("Ingrese unidades:")
    if not validar_codigo(cod):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not vilidar_nombre(nom):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_categoria(cat):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_marca(mar):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_peso(pes):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_importado(imp):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_cachorro(cah):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_precio(pre):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    if not validar_unidad(uni):
        print("ERROR : El codigo no puede estar vacio. ")
        return
    nuevo_producto ={
        "codigo": codigo.strip(),
        "nombre" : nombre.strip(),
        "categiria": categoria.strip(),
        "marca" : marca.strip(),
        "peso" : float(peso),
        "importado" : importado if True == "s"or "S" else False == "n" or "N",
        "cachorro" : cachorro if True == "s"or "S" else False == "n" or "N",
        "precio" : int(precio),
        "unidad" : int(unidad)

    }
    lista_de_productos.append(nuevo_producto)
    print("Producto registrado correctamente")
def localizar_producto(lista_de_productos,nombre_buscar):
    for i in renge(len(lista_de_productos)):
        if lista_de_productos[i]["nombre"].lower() == nombre_buscar.strip().lower():
            return i
        return -1
def mostrar_productos(lista_de_productos):
    for producto in lista_de_productos:
        if producto ["producto"] :
            producto["precio"] = True
        else:
            producto["precio"] = False










