"""
===========================================================
   ITERATOR: Recorrido de Inventario en un Videojuego
===========================================================

Este ejemplo muestra el patrón Iterator aplicado a un inventario
de videojuego. Permite recorrer los objetos del inventario sin
exponer la estructura interna de almacenamiento.

Características:
 - Iterador personalizado con soporte para filtrado (por tipo)
 - Inventario que encapsula la lista interna de ítems
 - Ejecución manual con `if __name__ == "__main__"` para pruebas
"""
from typing import List, Iterator, Optional


class Item:
    """Representa un objeto en el inventario."""

    def __init__(self, name: str, item_type: str):
        self.name = name
        self.type = item_type  # p.ej. 'arma', 'consumible', 'armadura'

    def __repr__(self):
        return f"Item(name='{self.name}', type='{self.type}')"


class InventoryIterator(Iterator[Item]):
    """Iterador que recorre una lista de Item. Permite un filtro opcional
    por tipo de ítem para iterar solo una subcolección.
    """

    def __init__(self, items: List[Item], filter_type: Optional[str] = None):
        self._items = items
        self._filter = filter_type
        self._index = 0
        # Precomputamos la lista de indices válidos para simplificar next()
        if self._filter is None:
            self._valid_indices = list(range(len(items)))
        else:
            self._valid_indices = [i for i, it in enumerate(items) if it.type == self._filter]

    def __iter__(self):
        return self

    def __next__(self) -> Item:
        if self._index < len(self._valid_indices):
            item = self._items[self._valid_indices[self._index]]
            self._index += 1
            return item
        raise StopIteration


class Inventory:
    """Colección que almacena objetos y proporciona un iterador.

    La implementación interna usa una lista, pero el cliente nunca
    necesita conocerla: obtiene un iterador y recorre los elementos.
    """

    def __init__(self):
        self._items: List[Item] = []

    def add_item(self, item: Item):
        """Agrega un Item al inventario."""
        self._items.append(item)

    def remove_item(self, item: Item):
        """Elimina un Item del inventario si existe."""
        try:
            self._items.remove(item)
        except ValueError:
            print(f"[Inventory] Intento de eliminar item no presente: {item}")

    def __iter__(self) -> InventoryIterator:
        """Retorna un iterador que recorre todos los ítems."""
        return InventoryIterator(self._items)

    def iter_type(self, item_type: str) -> InventoryIterator:
        """Retorna un iterador que recorre solo los ítems del tipo dado."""
        return InventoryIterator(self._items, filter_type=item_type)


# ============================================================
# Ejecución manual / demostración
# ============================================================

def ejemplo():
    print("=== Demostración de Iterator: Inventario de videojuego ===\n")

    inv = Inventory()
    inv.add_item(Item("Espada corta", "arma"))
    inv.add_item(Item("Poción de vida", "consumible"))
    inv.add_item(Item("Armadura ligera", "armadura"))
    inv.add_item(Item("Arco largo", "arma"))
    inv.add_item(Item("Poción de mana", "consumible"))

    print("Recorriendo todo el inventario:")
    for it in inv:
        print(" -", it)

    print("\nRecorriendo solo armas:")
    for it in inv.iter_type("arma"):
        print(" -", it)

    print("\nRecorriendo solo consumibles:")
    for it in inv.iter_type("consumible"):
        print(" -", it)


if __name__ == "__main__":
    ejemplo()
