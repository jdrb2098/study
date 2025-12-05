# Diseño de Patrones – README

## ¿Qué son los patrones de diseño?

Los patrones de diseño son **soluciones reutilizables y probadas** para problemas comunes en el diseño de software. No representan código específico, sino **guías y estructuras conceptuales** que ayudan a mejorar la creación de objetos, la organización de clases y la comunicación entre componentes.

---

## Clasificación por niveles

Los patrones pueden clasificarse según su escala y nivel de abstracción:

---

## Clasificación por propósito

Los patrones también se agrupan según su propósito principal:

### **1. Patrones Creacionales**

Se enfocan en **cómo crear objetos de forma flexible**.

#### **Singleton**

Garantiza que una clase tenga **una única instancia global**, útil para manejadores de configuración o conexiones a bases de datos.

#### **Factory Method**

Define una **interfaz para crear objetos**, permitiendo que las subclases decidan qué instancia generar. Ayuda a desacoplar la lógica de creación del código cliente.

---

### **2. Patrones de Comportamiento**

Se encargan de **cómo los objetos se comunican y reparten responsabilidades**.

#### **Strategy**

Permite definir **algoritmos intercambiables** en tiempo de ejecución, como distintos cálculos de envío o métodos de autenticación.

#### **Iterator**

Ofrece una forma uniforme de **recorrer elementos de una colección sin exponer su estructura interna**, aplicable a listas, árboles o colecciones personalizadas.

---

### **3. Patrones Estructurales**

Explican **cómo organizar clases y objetos en estructuras eficientes**.

#### **Adapter**

Convierte la **interfaz de una clase en otra que el cliente espera**, útil para integrar servicios externos con interfaces internas.

#### **Decorator**

Permite **agregar funcionalidades adicionales a un objeto dinámicamente**, sin modificar su clase original. Ejemplos: añadir compresión, logs o cifrado a un stream.

---
