nombre = "gilberth"
edad = 20
altura = 1.75
//comentario de una linea
print(nombre)
print(edad)
print(altura)
//lineas
print(f"mi nombre es {nombre}, mi edad es {edad} y mi altura es {altura} metros")

print("mi nombres es ", nombre )
print("mi edad es " + edad)
//
numero = 10
print(numero)
numero = 25
print(numero)

precio_str = "99.99"
precio_float = float(precio_str) 
print(type(precio_float))
print(type(precio_str))
cantidad_str = "5"
cantidad_int = int(cantidad_str)
print(precio_float * cantidad_int)

es_mayor_de_edad = True
tiene_licencia = False
print(f"¿Es mayor de edad? {es_mayor_de_edad} tiene licencia? {tiene_licencia}")

num1 = 10
num2 = 20
num3 = 30
suma_total = num1 + num2 + num3
promedio = suma_total / 3
print(f"La suma total es {suma_total} y el promedio es {promedio}")
