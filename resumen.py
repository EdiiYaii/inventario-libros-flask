def resumir(articulos, solo_bajas):
    visibles = []
    unidades = 0
    for articulo in articulos:
        if solo_bajas and articulo.cantidad > 2:
            continue
        visibles.append(articulo)
        unidades += articulo.cantidad
    return visibles, len(visibles), unidades
