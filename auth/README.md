# Seguridad y Autenticación: JWT, OAuth y Cookie-Based Auth (Resumen para Entrevista)

A continuación se presenta una explicación clara y resumida de los principales métodos de autenticación modernos: **JWT**, **OAuth** y **Cookie-Based Authentication**.

---
# Diferencia entre Autenticación y Autorización (Explicación Corta para Entrevista)

## 🔐 Autenticación (Authentication)
**Qué es:**  
Proceso de **verificar la identidad** de un usuario o sistema.  
Responde a la pregunta: **“¿Quién eres?”**

Ejemplos:
- Iniciar sesión con usuario y contraseña.  
- Login con Google/Facebook.  
- Validar un token JWT.

**Objetivo:**  
Confirmar que el usuario es quien dice ser.

---

## 🔑 Autorización (Authorization)
**Qué es:**  
Proceso que determina **qué puede hacer** un usuario una vez autenticado.  
Responde a la pregunta: **“¿Qué tienes permitido hacer?”**

Ejemplos:
- Un admin puede borrar usuarios; un usuario normal no.  
- Un rol tiene permiso para leer, pero no para escribir.  
- Un token OAuth con `scope=read` pero no `write`.

**Objetivo:**  
Controlar acceso a recursos y acciones.

---

## 🧩 Diferencia Clave

| Concepto        | Autenticación | Autorización |
|-----------------|---------------|--------------|
| ¿Qué valida?    | Identidad     | Permisos     |
| Pregunta        | ¿Quién eres?  | ¿Qué puedes hacer? |
| Ocurre antes o después | Primero | Después |
| Ejemplos | Usuario/contraseña, JWT | Roles, permisos, scopes |

---

## 🎯 Resumen Final
- **Autenticación = identificar.**  
- **Autorización = permitir o restringir acciones.**  
Ambos procesos trabajan juntos, pero **no son lo mismo**.

# 🔐 JWT (JSON Web Token)

**Qué es:**  
Un mecanismo de autenticación basado en **tokens firmados**. El servidor genera un token que el cliente guarda y envía en cada petición.

**Cómo funciona:**
1. El usuario se autentica (usuario/contraseña).
2. El servidor genera un **token JWT** firmado.
3. El cliente lo guarda (localStorage/cookie).
4. En cada petición se envía el token en el header `Authorization: Bearer <token>`.
5. El servidor valida la firma del token.

**Ventajas:**
- Stateless (no requiere guardar sesión en servidor).  
- Fácil de usar en APIs y microservicios.  
- Portable y rápido.

**Desventajas:**
- Si se filtra el token, es válido hasta que expire.  
- Difícil invalidar tokens antes del vencimiento.  
- Riesgo si se guarda en `localStorage` (XSS).

**Cuándo usarlo:**
- APIs REST.  
- Arquitecturas distribuidas.  
- Autenticación entre servicios.

---

# 🔑 OAuth 2.0

**Qué es:**  
Un **protocolo de autorización**, no autenticación, usado para permitir que una aplicación acceda a recursos de otra sin compartir credenciales.

Ejemplo: *"Iniciar sesión con Google / Facebook / GitHub"*.

**Cómo funciona (simplificado):**
1. El usuario es redirigido al proveedor (Google, etc.).  
2. Acepta permisos.  
3. El proveedor devuelve un **access token**.  
4. La aplicación usa ese token para acceder a la API del proveedor.

**Ventajas:**
- Muy seguro para aplicaciones de terceros.  
- Permite delegar identidad (SSO).  
- Control granular de permisos (scopes).

**Desventajas:**
- Más complejo de implementar.  
- Requiere redirecciones y manejo seguro de tokens.

**Cuándo usarlo:**
- Login social (Google, Facebook).  
- Acceso a APIs externas.  
- Sistemas grandes que requieren permisos y delegación.

---

# 🍪 Cookie-Based Authentication

**Qué es:**  
Método clásico donde el servidor crea una **sesión** y envía una cookie al usuario.  
En cada petición el navegador envía la cookie automáticamente.

**Cómo funciona:**
1. Usuario inicia sesión.  
2. El servidor crea una sesión y guarda información en memoria/DB.  
3. Se envía una **cookie de sesión** al cliente.  
4. El navegador envía la cookie automáticamente en cada request.  
5. El servidor verifica la sesión en cada llamada.

**Ventajas:**
- Muy seguro si se usa `HttpOnly` + `Secure`.  
- Ideal para aplicaciones web tradicionales.  
- Fácil invalidar sesiones.

**Desventajas:**
- Requiere almacenar sesión en servidor (stateful).  
- No ideal para microservicios.  
- Vulnerable si no se configuran bien las cookies.

**Cuándo usarlo:**
- Aplicaciones web con backend monolítico.  
- Cuando se requiere manejo robusto de sesiones.  
- Cuando se controla todo desde un mismo dominio.

---

# 🧩 Resumen Comparativo

| Característica | JWT | OAuth 2.0 | Cookie-Based |
|----------------|-----|-----------|--------------|
| Tipo | Token | Protocolo de autorización | Sesiones clásicas |
| Estado del servidor | Stateless | Variable | Stateful |
| Complejidad | Baja | Alta | Baja |
| Ideal para | APIs y microservicios | Login social, permisos delegados | Web apps tradicionales |
| Seguridad | Alta si se usa bien | Muy alta | Alta con cookies seguras |

---

# 🎯 Conclusión

- **JWT**: perfecto para APIs y microservicios.  
- **OAuth 2.0**: ideal para autorización delegada (Google/Facebook Login).  
- **Cookie-Based Auth**: excelente para web apps donde el servidor maneja sesiones.

Cada método tiene su propósito; la elección depende del tipo de aplicación y del nivel de seguridad requerido.

---
