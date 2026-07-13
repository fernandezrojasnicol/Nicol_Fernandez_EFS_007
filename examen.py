peliculas = {#nombre        genero  durac  c   idioma     3d
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}             # 0               1               2    3      4       5

cartelera = {#$   cupos
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}#             1   2

def menu_principal():
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
#################################################################
#VALIDACIONES#
def validar_op(op):
    if op<0 or op>6:
        print("opcion invalida")

def validar_titulo(titulo):
    if titulo.strip>0 or titulo!="" " ":
     True
# def validar_codigo(codigo): debemos comparar que el coodigo no exista dentro del diccionario
#     if codigo.strip!=0 or codigo!="" " ":
#         for codigo in peliculas
def validar_genero(genero):
    if genero.strip>0 or genero!="" " ":
        True
    else:
        False
def validar_duracion(duracion):
    if duracion>0:
        True
    else:
        False
def validar_clasificacion(clasificacion):
    if clasificacion.lower =="a" or "b" or "c":
        True
    else:
        False
def validar_idioma(idioma):
    if idioma!= "" or "":
        True
    else:
        False
def validar_3d(es_3d):
    if es_3d=="s" or "S":
        True
    elif es_3d=="n" or "N":
        False
    else:
        print("ingrese s=si o n=no")
def validar_precios(precio):
    if precio>0:
        True
    else:
        False

def validar_cupos(cupos):
    if cupos>=0:
        True
    else: 
        print("ingrese un numero igual o mayor que 0")
###############################################################
    
# def cupos_genero(genero): #falta
#      for genero.lower in peliculas[1]:
#          if 
        
        

def busqueda_precio(p_min, p_max): #falta
    if p_max>cartelera[2]>p_min:
        print(f"las peliculas encontradas son:" [peliculas])
        #Revisaaaaaaaaaa
    else:
        print=("no hay peliculas en ese rango de precios")

def agregar_pelicula(agregar):

    peliculas.append(
        "codigo":codigo
        "titulo": titulo
        "genero":genero
        "duracion":duracion
        "clasificacion":clasificacion
        "idioma":idioma
        "es_3d":s/n
        "precio":precio
        "cupos":cupos
    )
    print("pelicula agregada")

def eliminar_pelicula(eliminar):
    if eliminar==peliculas[0]:
     peliculas.pop[eliminar]


# def actualizar_precio_peliculas(codigo, nuevo_precio): 
    


while True:
    try:
        menu_principal()
        op=int(input("Seleccione una opcion: "))
        validar_op(op)
        match op:
            case 1: 
                genero=input("ingrese el genero a consultar: ")
                # cupos_genero
            case 2:
                p_min=int(input("ingrese el precio minimo:" ))
                if p_min>0:
                    print("el precio minimo ingresado no es valido, debe ser mayor a 0")
                p_max=int(input("ingrese el precio maximo: "))
                if p_max<p_min:
                    print(f"el precio maximo debe ser mayor al precio minimo {p_min}")
                # busqueda_precio()
            case 3:
                codigo=input("Ingrese el codigo de la pelicula: ")
                nuevo_precio=int(input("ingrese el nuevo precio: "))
            case 4:
                codigo=input("ingres el codigo de la pelicula que desea ingresar: ")
                ####falta
                titulo=input("ingrese el titulo de la pelicula: ")
                validar_titulo
                genero=input("ingrese el genero de la pelicula: ")
                validar_genero
                duracion=int(input("ingrese la duracion de la pelicula: "))
                validar_duracion
                clasificacion=input("ingrese la clasificacion de la pelicula: ")
                validar_clasificacion
                idioma=input("ingrese el idioma de la pelicula: ")
                validar_idioma
                es_3d=input("es 3D?: (S/N)")
                validar_3d
                precio=int("ingrese el precio de la entrada: ")
                validar_precios
                cupos=int(input("ingrese la cantidad de cupos: "))
                validar_cupos
                agregar_pelicula()
                
            case 5:
                eliminar=input("ingrese la pelicyla que desea eliminar: ")

            case 6:
                print("Programa finalizado")
                break
            case _:
                print("ingrese una opcion valida")
    except ValueError as e:
        print(e)