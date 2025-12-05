# Bases de Datos Relacionales vs No Relacionales (Resumen para Entrevista)

## Bases de Datos Relacionales (SQL)

**Definición:**  
Organizan la información en **tablas** con filas y columnas. Utilizan **SQL** para consultas y mantienen relaciones entre datos.

### Ventajas
- Estructura clara y consistente.  
- Soportan **ACID** (alta integridad de datos).  
- Buenas para datos con relaciones complejas.  
- Fáciles de consultar con SQL.

### Desventajas
- Menos flexibles ante cambios en el esquema.  
- No escalan horizontalmente tan fácil.  
- Pueden ser más lentas con grandes volúmenes no estructurados.

### Cuándo usarlas
- Datos altamente estructurados.  
- Sistemas financieros, ERP, inventarios, e-commerce.  
- Cuando la integridad es crítica.

---

## Bases de Datos No Relacionales (NoSQL)

**Definición:**  
Almacenan datos sin necesidad de un esquema fijo. Se organizan en documentos, key-value, grafos o columnas.

### Ventajas
- Muy flexibles (sin esquema rígido).  
- Escalan horizontalmente con facilidad.  
- Ideales para grandes volúmenes y datos no estructurados.  
- Alto rendimiento en lecturas/escrituras masivas.

### Desventajas
- No garantizan ACID en todos los casos.  
- Menos adecuadas para relaciones complejas.  
- Cada tipo requiere un modelo mental distinto (documentos, grafos, etc.).

### Cuándo usarlas
- Apps con crecimiento rápido.  
- Sistemas distribuidos y de alta escala.  
- Datos semiestructurados o no estructurados.  
- Caches, logs, analítica, IoT.

---

## Resumen Comparativo

| Característica | Relacional (SQL) | No Relacional (NoSQL) |
|----------------|-------------------|------------------------|
| Estructura     | Tablas y columnas | Flexible, sin esquema |
| Escalabilidad  | Vertical          | Horizontal            |
| Integridad     | Muy alta (ACID)   | Variable              |
| Rendimiento    | Moderado          | Muy alto en grandes cargas |
| Uso ideal      | Datos estructurados y críticos | Grandes volúmenes y flexibilidad |

---
