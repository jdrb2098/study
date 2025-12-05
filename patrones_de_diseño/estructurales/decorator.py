"""
===========================================================
   DECORATOR (usando decoradores reales de Python)
===========================================================

Este ejemplo explica cómo el *patrón Decorator* también se puede
implementar usando **decoradores reales de Python**, que son una
forma elegante de aplicar comportamiento adicional a funciones
sin modificar su código original.

📌 En videojuegos esto puede modelar:
 - Buffs temporales a habilidades (aumentar daño, crítico, etc).
 - Efectos aplicados dinámicamente en runtime.
 - Modificadores aplicados en cadena.

Los decoradores en Python se comportan exactamente como el patrón
Decorator tradicional: toman una función, le agregan lógica antes o
después, y devuelven una función "decorada".

En este caso decoramos un ataque base para convertirlo en ataques con:
 - ⚡ daño aumentado
 - 🔥 ataque de fuego
 - 🎯 golpe crítico

Y los decoradores se pueden apilar dinámicamente.
"""

# ============================================================
# Decoradores como buffs para ataques
# ============================================================


def buff_damage(extra_damage):
    """Decorador que añade daño extra a un ataque.
    Simula un power-up temporal (ej: fuerza aumentada)."""
    def decorator(func):
        def wrapper():
            base_desc, base_damage = func()
            return base_desc + f" + buff daño (+{extra_damage})", base_damage + extra_damage
        return wrapper
    return decorator


def fire_effect(func):
    """Decorador que añade efecto de fuego al ataque."""
    def wrapper():
        base_desc, base_damage = func()
        return base_desc + " + fuego 🔥", base_damage + 5
    return wrapper


def critical_strike(func):
    """Decorador que aplica una probabilidad de crítico.
    Para simplificar, siempre aplica crítico x2."""
    def wrapper():
        base_desc, base_damage = func()
        critical_damage = base_damage * 2
        return base_desc + " + crítico 🎯 (x2)", critical_damage
    return wrapper


# ============================================================
# Uso REAL con sintaxis @decorator
# ============================================================

# En este ejemplo, creamos ataques decorados usando la sintaxis
# @decorator directamente sobre funciones.

@fire_effect
@buff_damage(5)
def ataque_buff_fuego():
    return "Ataque básico con espada", 10


@critical_strike
@fire_effect
def ataque_fuego_critico():
    return "Ataque básico con espada", 10


# ============================================================
# Ataque base sin efectos
# ============================================================

def base_attack():
    """Ataque simple del jugador sin mejoras."""
    return "Ataque básico con espada", 10


# ============================================================
# Ejemplo apilando decoradores dinámicamente
# ============================================================

def ejemplo():
    print("=== Demonstración Decorator usando decoradores de Python ===")

    # 1. Ataque sin decoradores
    desc, dmg = base_attack()
    print("[1] Ataque base:")
    print(" -", desc)
    print(" - Daño:", dmg, "")

    # 2. Decorar en runtime: fuego
    fire_attack = fire_effect(base_attack)
    desc, dmg = fire_attack()
    print("[2] Ataque con Fuego:")
    print(" -", desc)
    print(" - Daño:", dmg, "")

    # 3. Decorar en runtime: daño extra + fuego
    powered_fire = buff_damage(7)(fire_effect(base_attack))
    desc, dmg = powered_fire()
    print("[3] Fuego + Buff de Daño:")
    print(" -", desc)
    print(" - Daño:", dmg, "")

    # 4. Apilar varios decoradores: buff + fuego + crítico
    crazy_attack = critical_strike(buff_damage(5)(fire_effect(base_attack)))
    desc, dmg = crazy_attack()
    print("[4] Buff + Fuego + Crítico (apilado):")
    print(" -", desc)
    print(" - Daño final:", dmg, "")


if __name__ == "__main__":
    print("============================================")
    print(" Ejecutando ejemplo: Decorator con decoradores Python")
    print("============================================")
    ejemplo()
