"""
===========================================================
   FACTORY METHOD: Creación de Enemigos en un Videojuego
===========================================================

Este patrón permite delegar la creación de objetos a subclases,
favoreciendo la extensibilidad. En videojuegos es muy común
cuando queremos crear enemigos, armas o power-ups según el nivel,
el bioma, la dificultad, etc.

En este ejemplo implementamos un EnemyFactory que define un método
factory para crear enemigos. Cada sub-fábrica crea un tipo distinto.
"""
from abc import ABC, abstractmethod


# ============================================================
# Productos (Enemigos)
# ============================================================

class Enemy(ABC):
    """Clase base abstracta para todos los enemigos."""

    @abstractmethod
    def attack(self):
        pass


class Goblin(Enemy):
    def attack(self):
        print("🗡️ El Goblin ataca con daga!")


class Orc(Enemy):
    def attack(self):
        print("🔨 El Orco golpea con un mazo pesado!")


class Dragon(Enemy):
    def attack(self):
        print("🔥 El Dragón lanza una llamarada infernal!")


# ============================================================
# Creador (Factory Method)
# ============================================================

class EnemyFactory(ABC):
    """
    Clase creadora que declara el método factory.
    Las subclases deciden qué objeto crear.
    """

    @abstractmethod
    def create_enemy(self) -> Enemy:
        pass

    def spawn_enemy(self) -> Enemy:
        """
        Método que usa el factory para crear un enemigo
        y ejecutar alguna lógica adicional (logging, animación, etc.)
        """
        enemy = self.create_enemy()
        print("[Factory] Enemigo generado en el mapa...")
        return enemy


# ============================================================
# Factorías concretas
# ============================================================

class GoblinFactory(EnemyFactory):
    def create_enemy(self) -> Enemy:
        return Goblin()


class OrcFactory(EnemyFactory):
    def create_enemy(self) -> Enemy:
        return Orc()


class DragonFactory(EnemyFactory):
    def create_enemy(self) -> Enemy:
        return Dragon()


# ============================================================
# Ejemplo práctico del patrón
# ============================================================

def ejemplo():
    print("=== Generando enemigos usando Factory Method ===\n")

    factories = [GoblinFactory(), OrcFactory(), DragonFactory()]

    for factory in factories:
        enemy = factory.spawn_enemy()
        enemy.attack()
        print("-")


if __name__ == "__main__":
    print("============================================")
    print(" Ejecutando ejemplo: Factory Method (Enemigos)")
    print("============================================\n")
    ejemplo()
