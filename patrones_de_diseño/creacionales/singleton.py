"""
===========================================================
   SINGLETON: GameManager
   Uso típico en videojuegos: Manejar el estado global.
===========================================================

Este patrón garantiza que exista UNA sola instancia del
GameManager durante toda la ejecución del juego. Esto evita
inconsistencias entre estados y facilita que cualquier parte
del juego acceda al mismo estado global (nivel, vidas, score).

Ejemplo de uso común:
 - Controlar el nivel actual
 - Administrar vidas del jugador
 - Administrar el puntaje global
 - Manejar pausa o eventos del sistema de juego
"""

class GameManager:
    """
    Clase que controla el estado global del videojuego.
    Implementa el patrón Singleton usando __new__ para asegurar
    una única instancia en memoria.
    """

    _instance = None  # Variable de clase que almacenará la única instancia

    def __new__(cls):
        """
        Método especial que controla la creación del objeto.
        Si la instancia no existe, la crea. Si ya existe, retorna la misma.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)

            # Inicialización de atributos globales del juego
            cls._instance.level = 1
            cls._instance.lives = 3
            cls._instance.score = 0

        return cls._instance

    # -------------------------
    # Métodos funcionales
    # -------------------------

    def add_score(self, points: int):
        """
        Suma puntos al score global del juego.
        """
        self.score += points
        print(f"[GameManager] Score actualizado: {self.score}")

    def lose_life(self):
        """
        Resta una vida al jugador.
        """
        self.lives -= 1
        print(f"[GameManager] Vida perdida. Vidas restantes: {self.lives}")

    def next_level(self):
        """
        Avanza al siguiente nivel.
        """
        self.level += 1
        print(f"[GameManager] Avanzando al nivel {self.level}")


# ============================================================
# Ejecución manual del ejemplo
# ============================================================

def ejemplo():
    """
    Ejemplo práctico del uso del Singleton.
    gm1 y gm2 deberían apuntar a la MISMA instancia.
    """

    print("Creando instancias gm1 y gm2...")

    gm1 = GameManager()
    gm2 = GameManager()

    print("\nDemostrando cambios globales...")
    gm1.add_score(100)   # Cambia score global
    gm2.lose_life()      # gm2 también modifica el mismo estado
    gm1.next_level()     # Estado compartido

    print("\n¿gm1 y gm2 son la misma instancia?:", gm1 is gm2)
    print("ID de gm1:", id(gm1))
    print("ID de gm2:", id(gm2))


if __name__ == "__main__":
    print("============================================")
    print("  Ejecutando ejemplo de Singleton: GameManager")
    print("============================================")
    ejemplo()
