# Definir una lista
mi_lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Obtener una porción desde el inicio hasta el índice 6 (sin incluir)
porcion1 = mi_lista[:6]
print(porcion1)  # Imprime [1, 2, 3, 4, 5, 6]

# Obtener una porción desde el índice 7 hasta el final
porcion2 = mi_lista[7:]
print(porcion2)  # Imprime [8, 9, 10]

# Obtener una porción desde el índice 2 hasta el índice 8 (sin incluir)
porcion3 = mi_lista[2:8]
print(porcion3)  # Imprime [3, 4, 5, 6, 7, 8]

# Utilizar índices negativos para contar desde el final
porcion4 = mi_lista[-5:-1]
print(porcion4)  # Imprime [6, 7, 8, 9]

# Obtener toda la lista (equivalente a lista[:])
copia_completa = mi_lista[:]
print(copia_completa)  # Imprime [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Obtener una porción con un paso (cada segundo elemento)
porcion_con_paso = mi_lista[::2]
print(porcion_con_paso)  # Imprime [1, 3, 5, 7, 9]



0


#append para agregar algo al final de la lista

lista_numeros = [1, 2, 3, 4, 5]
lista_strings = ['apple', 'banana', 'cherry']
lista_mixta = [1, 'dos', True, 4.5]

primer_elemento = lista_numeros[0]
segundo_elemento = lista_strings[1]
ultimo_elemento = lista_mixta[-1]

long = len(lista_mixta)
print(long)

lista_numeros.append(6)

lista_strings.insert(1, "orange")

ultimo_elemento = lista_numeros.pop()
lista_strings.remove("banana")

lista_numeros.sort()

lista_mixta.reverse() 

#sorted para desordenar la lista




0



# Creación de una tupla
coordenadas = (3, 7)

# Acceso a elementos
x = coordenadas[0]  # x es igual a 3

# Longitud de la tupla
longitud = len(coordenadas)  # longitud es igual a 2

# Desempaquetado de tuplas
a, b = coordenadas  # a es igual a 3, b es igual a 7

# Concatenación de tuplas
tupla1 = (1, 2, 3)
tupla2 = ('a', 'b', 'c')
tupla_concatenada = tupla1 + tupla2  # tupla_concatenada es igual a (1, 2, 3, 'a', 'b', 'c')

# Creación de un objeto range
mi_rango = range(0, 10, 2)

# Iteración sobre el rango
for numero in mi_rango:
    print(numero)  # Imprime 0, 2, 4, 6, 8

# Convertir el rango en una lista
lista_mi_rango = list(mi_rango)  # lista_mi_rango es igual a [0, 2, 4, 6, 8]

# Verificar si un valor está en el rango
esta_en_rango = 3 in mi_rango  # devuelve False


