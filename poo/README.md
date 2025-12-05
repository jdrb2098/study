# Programación Orientada a Objetos (POO) en Python

La **Programación Orientada a Objetos (POO)** es un paradigma que organiza el código en **objetos**, los cuales representan entidades del mundo real con **atributos** (datos) y **métodos** (comportamientos).

Este documento explica de manera sencilla los conceptos principales de POO en Python.

---

## ¿Qué es un Objeto?

Un **objeto** es una instancia de una **clase**.  
Una **clase** es un molde o plantilla; el objeto es el resultado.

Ejemplo:

```python
class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

firulais = Perro("Firulais", 3)  # firulais es un objeto
```

## ¿Qué es una Clase?

Una clase define la estructura y el comportamiento de los objetos que se crean a partir de ella.
Incluye:

- Atributos → características

- Métodos → acciones

Ejemplo:

```python
class Auto:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
    
    def arrancar(self):
        print(f"El auto {self.marca} {self.modelo} está arrancando")
```

## Los 4 Pilares de la POO en Python

La POO se basa en cuatro conceptos fundamentales:
Encapsulamiento, Abstracción, Herencia y Polimorfismo.

### Encapsulamiento
El encapsulamiento permite proteger los datos y controlar cómo se accede a ellos.
En Python se usa:
- _atributo → protegido (convención)

- __atributo → privado (name mangling)

Ejemplo:

```python
class CuentaBancaria:
    def __init__(self, saldo_inicial):
        self.__saldo = saldo_inicial  # atributo privado
    
    def depositar(self, cantidad):
        self.__saldo += cantidad
    
    def obtener_saldo(self):
        return self.__saldo
```

### Abstracción
La abstracción consiste en ocultar detalles internos y mostrar solo lo esencial.
Se enfoca en qué hace un objeto, no en cómo lo hace.

Ejemplo usando ABC (clases abstractas):

```python
from abc import ABC, abstractmethod

class Personaje(ABC):
    @abstractmethod
    def atacar(self):
        pass

class Guerrero(Personaje):
    def atacar(self):
        return "El guerrero ataca con su espada"

class Mago(Personaje):
    def atacar(self):
        return "El mago lanza un hechizo"
```

### Herencia

La herencia permite crear una clase basada en otra, reutilizando atributos y métodos.

Ejemplo:

```python

class Animal:
    def sonido(self):
        return "Hace un sonido"

class Perro(Animal):
    def sonido(self):
        return "Guau!"

class Gato(Animal):
    def sonido(self):
        return "Miau"
```

### Polimorfismo

El polimorfismo permite que diferentes objetos respondan al mismo método de maneras distintas.

Ejemplo:

```python

class Ave:
    def volar(self):
        return "El ave está volando"

class Aguila(Ave):
    def volar(self):
        return "El águila vuela alto y rápido"

class Pinguino(Ave):
    def volar(self):
        return "El pingüino no puede volar"

# Uso del polimorfismo
aves = [Aguila(), Pinguino()]

for ave in aves:
    print(ave.volar())
```
