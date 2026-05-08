# Sistema de Préstamos de Equipos - SENA

## Descripción
Este proyecto es una implementación práctica de Programación Orientada a Objetos (POO) en Python, diseñada para gestionar el flujo de préstamos de herramientas tecnológicas en un ambiente educativo. 

## Estructura del Proyecto
El sistema se basa en cuatro pilares fundamentales:
* **Clase Equipo**: Gestiona la información técnica del hardware[cite: 1].
* **Clase Usuario**: Registra los datos de aprendices e instructores[cite: 1].
* **Clase Prestamo**: Controla la relación entre el equipo y el usuario, incluyendo fechas[cite: 1].
* **Gestión de Colecciones**: Se utilizan listas y diccionarios para organizar los datos de manera eficiente[cite: 1].

## Aplicación de Encapsulación
Siguiendo las instrucciones del taller, se aplicó **encapsulación de atributos sensibles**[cite: 1]:
* El estado de **disponibilidad** del equipo (`__disponible`) es privado. Solo se puede modificar a través de los métodos específicos de `prestar()` y `devolver()`.
* Esto garantiza que el inventario no se altere de forma accidental desde fuera de la lógica del sistema.

## Ejemplos de Ejecución
1. El sistema permite registrar un equipo (ej. Laptop HP).
2. Se registra un usuario con su rol (Aprendiz).
3. Al realizar un préstamo, el sistema valida la disponibilidad y cambia el estado automáticamente.
4. Se muestra en consola el reporte del equipo actualizado.

## Reflexión Personal
Este proyecto me ayudó a entender cómo la POO permite modelar problemas del mundo real de forma organizada. La encapsulación es, sin duda, el mayor aprendizaje, ya que protege la integridad de la información en sistemas críticos como el de inventarios.