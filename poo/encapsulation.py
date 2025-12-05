"""
Ejemplo de Encapsulamiento (Encapsulation)
- Contexto: Clase `Player` que protege atributos internos como vida (hp)
y provee métodos controlados para modificarlos.
"""


class Player:
    def __init__(self, name, hp=100):
        self.name = name
        self._hp = hp  # atributo "privado" por convención

    def take_damage(self, amount):
        self._hp = max(0, self._hp - amount)
        print(f"{self.name} recibe {amount} de daño. HP ahora: {self._hp}")

    def heal(self, amount):
        self._hp += amount
        print(f"{self.name} se cura {amount}. HP ahora: {self._hp}")

    def get_hp(self):
        return self._hp


def ejemplo():
    print("=== Encapsulamiento: control de acceso a HP ===\n")
    p = Player('Aventurero')

    print('HP inicial:', p.get_hp())
    p.take_damage(30)
    p.heal(20)
    # Intento de modificar directamente (no recomendado)
    p._hp = 999
    print('HP tras modificación directa (no recomendada):', p.get_hp())
    print('Conclusión: use métodos públicos para preservar invariantes')


if __name__ == '__main__':
    ejemplo()
