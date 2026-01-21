import random

def jugar():
    p1_nombre = "Guerrero"
    p1_hp = 100
    p1_atk = 10

    e1_nombre = "Orco"
    e1_hp = 50
    e1_atk = 5

    print(f"Empieza batalla: {p1_nombre} vs {e1_nombre}")

    while p1_hp > 0 and e1_hp > 0:
        # Turno jugador
        dado = random.randint(1, 6)
        if dado > 3:
            e1_hp -= p1_atk
            print(f"Golpeas al orco! HP restante: {e1_hp}")
        else:
            print("Fallaste!")

        if e1_hp <= 0:
            print("Ganaste!")
            break

        # Turno enemigo
        p1_hp -= e1_atk
        print(f"Te golpean! HP: {p1_hp}")

    if p1_hp <= 0:
        print("Perdiste...")

if __name__ == "__main__":
    jugar()
