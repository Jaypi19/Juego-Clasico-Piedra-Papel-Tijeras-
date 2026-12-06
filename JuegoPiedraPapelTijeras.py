jugador1=input("Elija su opcion: piedra, papel o tijera: ")
jugador2=input("Elija su opcion: piedra, papel o tijera: ")

jugador1=jugador1.lower()
jugador2=jugador2.lower()   

while jugador1==jugador2:
    print("Empate, elija otra vez")
    jugador1=input("Elija su opcion: piedra, papel o tijera: ")
    jugador2=input("Elija su opcion: piedra, papel o tijera: ")
    if jugador1!=jugador2:
        break
if jugador1=="piedra" and jugador2=="tijera":
    print("Jugador 1 gana")
elif jugador1=="papel" and jugador2=="piedra":
    print("Jugador 1 gana")
elif jugador1=="tijera" and jugador2=="papel":
    print("Jugador 1 gana")
else:
    print("Jugador 2 gana")    

