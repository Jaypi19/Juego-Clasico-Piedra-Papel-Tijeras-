print("Hola, bienvenido al juego de Piedra, Papel o Tijera")

nombre1 = input("Jugador 1, ingresa tu nombre: ")
nombre2 = input("Jugador 2, ingresa tu nombre: ")

jugador1 = input(f"{nombre1}, elija su opción (piedra, papel o tijera): ").lower()
jugador2 = input(f"{nombre2}, elija su opción (piedra, papel o tijera): ").lower()

while jugador1 == jugador2:
    print("Empate, elijan otra vez.")
    jugador1 = input(f"{nombre1}, elija su opción (piedra, papel o tijera): ").lower()
    jugador2 = input(f"{nombre2}, elija su opción (piedra, papel o tijera): ").lower()

if (jugador1 == "piedra" and jugador2 == "tijera") or \
   (jugador1 == "papel" and jugador2 == "piedra") or \
   (jugador1 == "tijera" and jugador2 == "papel"):
    print(f"¡{nombre1} gana!")
else:
    print(f"¡{nombre2} gana!")
