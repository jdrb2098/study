"""
===========================================================
   STRATEGY: Comportamiento de Armas en un Videojuego
===========================================================

Este ejemplo usa el patrón Strategy para permitir que un personaje
cambie dinámicamente el tipo de arma que utiliza. Cada arma define
su propia estrategia de ataque.

Ejemplos de estrategias:
 - SwordAttack: Ataque cuerpo a cuerpo rápido.
 - BowAttack: Ataque a distancia con flecha.
 - MagicAttack: Ataque mágico con alto daño.

El jugador puede cambiar de arma en tiempo de ejecución sin modificar
la clase Player.
"""

from abc import ABC, abstractmethod


# ============================================================
# Estrategias de ataque
# ============================================================

class AttackStrategy(ABC):
    """Interfaz común para ataques."""

    @abstractmethod
    def attack(self) -> str:
        pass


class SwordAttack(AttackStrategy):
    def attack(self) -> str:
        return "Ataca con espada: golpe rápido y preciso"


class BowAttack(AttackStrategy):
    def attack(self) -> str:
        return "Dispara una flecha: ataque a distancia"


class MagicAttack(AttackStrategy):
    def attack(self) -> str:
        return "Lanza hechizo mágico: gran daño en área"


# ============================================================
# Entidad Player que usa una estrategia de ataque
# ============================================================

class Player:
    """Jugador que puede cambiar el tipo de ataque dinámicamente."""

    def __init__(self, name: str, strategy: AttackStrategy):
        self.name = name
        self.strategy = strategy

    def set_strategy(self, strategy: AttackStrategy):
        """Cambia el arma/estrategia de ataque."""
        self.strategy = strategy
        print(f"[Player] {self.name} cambia arma a {type(strategy).__name__}")

    def perform_attack(self):
        action = self.strategy.attack()
        print(f"[Player] {self.name} acción: {action}")


# ============================================================
# Ejecución manual / ejemplo práctico
# ============================================================

def ejemplo():
    print("=== Demonstración Strategy: Sistema de Armas ===")

    player = Player("Héroe", SwordAttack())

    print("-- Ataque inicial --")
    player.perform_attack()

    print("-- Cambia a arco --")
    player.set_strategy(BowAttack())
    player.perform_attack()

    print("-- Cambia a magia --")
    player.set_strategy(MagicAttack())
    player.perform_attack()


if __name__ == "__main__":
    # Encabezado de ejecución y demostración manual.
    # Ejecuta la función 'ejemplo' para imprimir el comportamiento
    # del patrón Strategy aplicado al sistema de armas.
    print("============================================")
    print(" Ejecutando ejemplo: Strategy (Sistema de Armas)")
    print("============================================")
    ejemplo()
