"""
Nuevo Ejemplo de **Abstracción (Abstraction)**


Contexto: Sistema de interacción en un videojuego.
Definimos una interfaz abstracta `Interactable` que obliga a los objetos
interactuables a implementar `interact()`, sin importar cómo funciona
internamente cada uno.
"""

from abc import ABC, abstractmethod


class Interactable(ABC):
    """Interfaz abstracta para objetos del mundo del juego."""

    @abstractmethod
    def interact(self, player_name: str):
        pass


class TreasureChest(Interactable):
    """Cofre que otorga monedas al jugador."""

    def __init__(self, gold_amount: int):
        self.gold_amount = gold_amount

    def interact(self, player_name: str):
        return f"{player_name} abre un cofre y obtiene {self.gold_amount} monedas de oro."


class SavePoint(Interactable):
    """Punto de guardado que almacena progreso."""

    def interact(self, player_name: str):
        return f"{player_name} guarda su progreso en el punto de guardado."


class TeleportPortal(Interactable):
    """Portal que teletransporta al jugador a una ubicación distinta."""

    def __init__(self, destination: str):
        self.destination = destination

    def interact(self, player_name: str):
        return f"{player_name} entra al portal y se teletransporta a {self.destination}."


if __name__ == "__main__":
    print("=== Ejemplo de Abstracción en Videojuegos ===")

    player = "Aldric"

    objects = [
        TreasureChest(150),
        SavePoint(),
        TeleportPortal("Bosque Encantado"),
    ]

    for obj in objects:
        print(obj.interact(player))
