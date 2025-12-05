# Seguridad Web: CORS, CSRF, CSP y HTTPS (Resumen Claro para Entrevista)

Este documento explica de manera simple y directa cuatro medidas de seguridad esenciales en aplicaciones web modernas: **CORS**, **CSRF**, **CSP** y **HTTPS**.

---

# 🌐 CORS (Cross-Origin Resource Sharing)

**Qué es:**  
Un mecanismo de seguridad del navegador que controla qué dominios pueden hacer solicitudes a tu servidor.

Ejemplo:  
`frontend.com` quiere consumir una API en `api.backend.com`.

**Para qué sirve:**  
Evita que sitios no autorizados consuman tu API.

**Cómo funciona:**  
El servidor responde con headers como:
- `Access-Control-Allow-Origin`
- `Access-Control-Allow-Methods`
- `Access-Control-Allow-Headers`

**Problema que resuelve:**  
Bloquea peticiones no seguras desde otros orígenes.

---

# 🛡️ CSRF (Cross-Site Request Forgery)

**Qué es:**  
Un ataque donde un usuario autenticado es engañado para ejecutar acciones sin querer (ej: transferir dinero, cambiar contraseña).

**Ejemplo real:**  
El usuario está logueado en su banco → visita una página maliciosa → la página envía una solicitud oculta al banco usando sus cookies.

**Cómo se previene:**
- Tokens CSRF (anti-forgery tokens).  
- Cookies `SameSite=Lax` o `Strict`.  
- Validación del origen: `Origin` y `Referer`.

**Problema que resuelve:**  
Evita que un atacante aproveche la sesión activa del usuario.
# ¿Qué son los Tokens CSRF?

Los **Tokens CSRF** (también llamados *anti-forgery tokens*) son valores únicos y aleatorios que un servidor genera y envía al cliente para prevenir ataques **CSRF (Cross-Site Request Forgery)**.

---

## 🔥 ¿Para qué sirven?

Sirven para asegurarse de que una petición viene **del usuario legítimo** y **desde la página correcta**, no desde un sitio malicioso.

---

## ⚙️ ¿Cómo funcionan?

1. El servidor genera un **token único** para el usuario.  
2. Ese token se envía al navegador, normalmente:
   - Dentro del HTML (input oculto)
   - Como parte del cuerpo de la petición  
   - Como header personalizado  
3. Cuando el cliente envía un formulario o request sensible, **debe incluir ese token**.  
4. El servidor valida que:
   - El token existe  
   - Es válido  
   - Coincide con el que él emitió  
5. Si no coincide → el servidor **rechaza la petición**.

---

## 🛡️ ¿Por qué evita ataques CSRF?

Porque un atacante puede hacer que el navegador envíe las **cookies** del usuario,  
pero **no puede adivinar ni obtener el token CSRF correcto**.

Sin el token correcto, la acción peligrosa no puede ejecutarse.

---

## 🧩 Ejemplo rápido

Formulario HTML con token:

```html
<form method="POST" action="/transfer">
  <input type="hidden" name="csrf_token" value="abc123xyz">
  <button>Enviar</button>
</form>
```

---

# 🔐 CSP (Content Security Policy)

**Qué es:**  
Una política enviada por el servidor que controla qué contenido puede ejecutar el navegador.

**Para qué se usa:**  
Mitigar ataques como **XSS (Cross-Site Scripting)**.

**Ejemplo de header CSP:**

**Beneficios:**
- Evita que scripts maliciosos se ejecuten.  
- Bloquea cargas no autorizadas de imágenes, fuentes o iframes.

**Problema que resuelve:**  
Reduce riesgos de inyección de código en el frontend.

---

# 🔒 HTTPS (HyperText Transfer Protocol Secure)

**Qué es:**  
Versión segura de HTTP que cifra toda la comunicación entre navegador y servidor usando TLS.

**Qué protege:**
- Datos en tránsito (contraseñas, tokens, cookies).  
- Contra ataques de **man-in-the-middle (MITM)**.  
- Contra escuchas (sniffing).

**Ventajas:**
- Encripta toda la comunicación.  
- Obligatorio para cookies `Secure` y mejor para JWT.  
- Requisito para SEO/Chrome.

**Problema que resuelve:**  
Evita que los datos sean interceptados o modificados en el camino.

---

# 🧩 Resumen Comparativo

| Tecnología | Qué previene | Qué controla | Tipo |
|-----------|--------------|--------------|------|
| **CORS** | Peticiones desde orígenes no autorizados | Quién puede consumir tu API | Configuración de servidor |
| **CSRF** | Acciones fraudulentas usando cookies del usuario | Solicitudes indeseadas | Token + políticas de cookies |
| **CSP** | Inyección de scripts (XSS) | Qué contenido es permitido | Header del servidor |
| **HTTPS** | Intercepción y manipulación de datos | Integridad y privacidad del tráfico | Protocolo de transporte |

---

# 🎯 Conclusión Final

- **CORS** → Controla quién puede acceder a tu API.  
- **CSRF** → Evita acciones no deseadas usando la sesión del usuario.  
- **CSP** → Protege contra scripts maliciosos y XSS.  
- **HTTPS** → Asegura la comunicación cifrada entre cliente y servidor.

Cada uno aborda un tipo distinto de vulnerabilidad, y juntos componen una base fuerte de seguridad web moderna.

---
