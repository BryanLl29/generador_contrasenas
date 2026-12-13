# Generador Seguro de Contraseñas
**Proyecto Integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

* **Integrante:** Bryan Llontop (BryanLl29)
* **Fecha:** Diciembre 2026

## Objetivo del Sistema
Desarrollar una aplicación de consola en Python capaz de generar contraseñas aleatorias criptográficamente seguras, mitigando el riesgo de accesos no autorizados y ataques de fuerza bruta mediante validaciones lógicas.

## Descripción de Funcionalidades
* **Personalización de seguridad:** Permite al usuario elegir incluir letras mayúsculas, números y símbolos especiales mediante estructuras condicionales (`if`).
* **Validación de longitud mínima:** Bloquea contraseñas menores a 8 caracteres para garantizar un estándar básico de protección.
* **Generación iterativa:** Utiliza un ciclo `for` junto con la librería `secrets` para construir la clave carácter por carácter, y un ciclo `while` para generar múltiples claves sin reiniciar el sistema.

## Estructura del Repositorio
* `ApredizajeAutonomo2/generador_contrasenas`: Código fuente completo en Python.
* `ApredizajeAutonomo2/mermaid-diagram-2026-12-06-164343.png`: Diagrama de flujo funcional del sistema.
