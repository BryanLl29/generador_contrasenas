# Generador Seguro de Contraseñas

Proyecto de lógica de programación desarrollado en **Python** para generar contraseñas aleatorias y seguras, permitiendo al usuario definir la longitud y elegir si desea incluir letras mayúsculas, números y símbolos especiales.

## Estructura del Repositorio
* `ApredizajeAutonomo2/generador_contrasenas`: Código fuente principal desarrollado en Python.
* `ApredizajeAutonomo2/mermaid-diagram-2026-12-06-164343.png`: Diagrama de flujo que representa la lógica condicional y repetitiva del programa.

## Criterios Técnicos e Investigación (Paso 1)
* **Uso de la librería `secrets` vs. `random`:** Tras analizar la documentación oficial de Python, se descartó el módulo estándar `random` (orientado a simulaciones) y se implementó `secrets`, diseñado específicamente para generar datos aleatorios criptográficamente seguros.
* **Validación de longitud mínima (8 caracteres):** Siguiendo estándares actuales de ciberseguridad, se incluyó una estructura condicional que bloquea contraseñas menores a 8 caracteres para reducir el riesgo ante ataques de fuerza bruta.

## Ejecución del Programa
1. Asegurarse de tener instalado **Python 3.x**.
2. Abrir el archivo en Visual Studio Code o ejecutarlo desde la terminal.
3. Ingresar la longitud deseada (mínimo 8) y responder `s` o `n` según las opciones requeridas.
