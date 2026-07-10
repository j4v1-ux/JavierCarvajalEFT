Peliculas = {
    "P101": ["Luz de Otoño", "drama", 110, "B", "Español", False],
    "P102": ["Noche Neón", "acción", 125, "C", "Ingles", True],
    "P103": ["Planeta Agua", "documental", 90, "A", "Español", False],
    "P104": ["Risa total", "comedia", 105, "A", "Español", True],
    "P105": ["Código Zero", "thriller", 118, "C", "Ingles", True],
    "P106": ["Viaje Lunar", "ciencia ficción", 132, "B", "ingles", False]
    }

cartelera = {
    "P101": [5990, 40],
    "P102": [7990, 0],
    "P103": [4990, 25],
    "P104": [6990, 12],
    "P105": [8990, 8],
    "P106": [7490, 3]
    }

def Mostrar_Menu():
    print("==============Menu Principal==============")
    print("1. Cupos por genero")
    print("2. Busqueda de peliculas por rango de precio")
    print("3. Actualizar precio de pelicula")
    print("4. Agregar pelicula")
    print("5. Eliminar pelicula")
    print("6. Salir")
    print("==========================================")

def cupos_genero(genero, cartelera):
    for clave, valor in cartelera.items():
        if codigo == clave:
            

def busqueda_precio(p_min, p_max):
    
def buscar_codigo(codigo,Peliculas):
    for clave,valor in Peliculas.items():
        if codigo == clave:
            print(f"{}")
def actualizar_precio(codigo, nuevo_precio):
    buscar_codigo(codigo)
def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):


def eliminar_pelicula(codigo):
    buscar_codigo(codigo)
    if codigo is True:
        del 

def leer_opcion():
    while True:
        try:
            int(input("ingrese una opción: "))
            if opcion > 0 or opcion <= 6:
                return opcion
                break
            else:
                raise ValueError
                
        except ValueError:
            print("Ingrese un numero entero mayor a 0, y menor a 6")

while True:
    Mostrar_Menu()
    leer_opcion()
    if opcion == 1:
        input("ingrese el nombre de la pelicula").lower

opcion = 0

while True:
    Mostrar_Menu()
    leer_opcion()

    if opcion == 1:
        genero = input("ingrese el genero de la pelicula").lower()
        for genero in peliculas:
            if genero is in peliculas:
                
    if opcion == 2:

    if opcion == 3:

    if opcion == 4:

    if opcion == 5:

    if opcion == 6:
        break
        
