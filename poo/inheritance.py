"""
Ejemplo de Herencia (Inheritance)
- Contexto: Tipo base `Enemy` y clases derivadas `Zombie` y `Robot`.
- Muestra reutilización de atributos y métodos, y extensión de comportamiento.
"""


class Enemy:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def attack(self):
        return f"{self.name} realiza un ataque genérico"

    def is_alive(self):
        return self.hp > 0


class Zombie(Enemy):
    def __init__(self, name='Zombie', hp=50):
        super().__init__(name, hp)

    def attack(self):
        return f"{self.name} muerde con hambre"


class Robot(Enemy):
    def __init__(self, name='Robot', hp=80):
        super().__init__(name, hp)

    def attack(self):
        return f"{self.name} dispara un rayo láser"

    def recharge(self):
        self.hp += 10
        return f"{self.name} recarga energía (+10 HP)"


def ejemplo():
    print("=== Herencia: Enemy -> Zombie / Robot ===\n")
    z = Zombie()
    r = Robot()

    print(z.attack())
    print(r.attack())
    print(r.recharge())
    print("Zombie vivo?", z.is_alive())


if __name__ == '__main__':
    ejemplo()
