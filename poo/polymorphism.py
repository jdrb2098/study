"""
Ejemplo de Polimorfismo (Polymorphism)
- Contexto: distintas armas que implementan `use()` con el mismo nombre
pero comportamientos diferentes. Se usan intercambiablemente.
"""


class Weapon:
    def use(self):
        raise NotImplementedError


class Sword(Weapon):
    def use(self):
        return "Golpe con espada: 10 daño"


class Bow(Weapon):
    def use(self):
        return "Disparo con arco: 8 daño a distancia"


class MagicStaff(Weapon):
    def use(self):
        return "Hechizo de fuego: 12 daño (área)"


class Player:
    def __init__(self, name):
        self.name = name
        self.weapon = None

    def equip(self, weapon: Weapon):
        self.weapon = weapon

    def attack(self):
        if not self.weapon:
            return f"{self.name} no tiene arma equipada"
        return f"{self.name} -> {self.weapon.use()}"


def ejemplo():
    print("=== Polimorfismo: Equipar diferentes armas ===\n")
    p = Player('Héroe')

    p.equip(Sword())
    print(p.attack())

    p.equip(Bow())
    print(p.attack())

    p.equip(MagicStaff())
    print(p.attack())


if __name__ == '__main__':
    ejemplo()
