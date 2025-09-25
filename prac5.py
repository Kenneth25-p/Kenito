
import random

opciones= ["piedra", "papel", "tijera"]

computadora = random.choice(opciones)

usuario = input("Elija su jugada(piedra, papel, tijera)").lower()
if usuario not in opciones:
    print("escoja una opcion valida")
else:
    print(f"el ordenador escogio: {computadora}")
    print(f"usted eligio: {usuario}")

    if usuario == computadora:
        print("empate")
    elif (computadora == "tijera" and usuario == "papel" )or(computadora == "piedra" and usuario == "tijera")or(computadora == "papel" and usuario == "piedra"):
        print("la computadora gana")
    else:
        print("Usuario gana")