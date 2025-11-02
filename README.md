# Concesionario POO - Python

**Autor:** [Tu Nombre]  
**Fecha:** 2 de Noviembre, 2025  
**Tema:** Encapsulamiento, Herencia, Abstracción y Polimorfismo

## Descripción

Sistema de gestión de concesionario que implementa los 4 pilares de la Programación Orientada a Objetos en Python:

1. **Encapsulamiento**: Atributos privados con prefijo `_` y acceso mediante propiedades
2. **Herencia**: Clases `Automovil` y `Moto` heredan de `Vehiculo`
3. **Abstracción**: Clase abstracta `Vehiculo` con método abstracto `impuesto()`
4. **Polimorfismo**: Lista de tipo padre que invoca métodos específicos de cada hijo

## Estructura del Proyecto

```
Concesionario/
│
├── vehiculo.py      # Clase abstracta padre
├── automovil.py     # Clase hija para automóviles
├── moto.py          # Clase hija para motos
├── main.py          # Script principal
└── README.md        # Este archivo
```

## Requisitos

- Python 3.7 o superior
- Módulo `abc` (incluido en la biblioteca estándar)

## Cómo Ejecutar

### Opción 1: Desde la terminal

```bash
cd /Users/rosasdoneloy/Desktop/Concesionario
python main.py
```

### Opción 2: Desde un IDE

1. A
