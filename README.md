# Sistema de Gestión de Restaurante

## Datos del estudiante

**Nombre:** Cristian Adriel Baño Lanche

---

## Descripción del sistema desarrollado

El presente proyecto consiste en el desarrollo de un sistema básico de gestión para un restaurante utilizando Programación Orientada a Objetos en Python.

El sistema permite representar productos de un restaurante mediante una clase general llamada **Producto** y clases especializadas como **Platillo** y **Bebida**. Además, cuenta con una clase de servicio llamada **Restaurante**, encargada de administrar los productos registrados y mostrar su información en consola.

El objetivo principal del proyecto es aplicar conceptos fundamentales de la Programación Orientada a Objetos como herencia, encapsulación y polimorfismo dentro de una estructura modular.

---

## Estructura del proyecto

El proyecto está organizado de la siguiente manera:

```text
restaurante_app/

├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

La carpeta **modelos** contiene las clases principales del sistema:

- `producto.py`: contiene la clase padre Producto.
- `platillo.py`: contiene la clase hija Platillo.
- `bebida.py`: contiene la clase hija Bebida.

La carpeta **servicios** contiene la clase:

- `restaurante.py`: administra la lista de productos registrados.

El archivo `main.py` funciona como punto de entrada del programa, donde se crean los objetos y se ejecuta el sistema.

---

## Relación de herencia aplicada

La herencia se implementa mediante la relación entre la clase padre **Producto** y sus clases hijas:

```text
Producto
├── Platillo
└── Bebida
```

La clase Producto contiene atributos comunes como nombre, precio y disponibilidad.

Las clases Platillo y Bebida heredan estos atributos utilizando `super()` y agregan características propias:

- Platillo incorpora el tipo de platillo.
- Bebida incorpora el volumen en mililitros.

Esto permite reutilizar código y crear clases más específicas.

---

## Atributo encapsulado

El atributo encapsulado dentro del proyecto es:

```python
__precio
```

Este atributo pertenece a la clase Producto y está protegido para evitar modificaciones directas desde fuera de la clase.

Para controlar su acceso se utilizan los métodos:

- `obtener_precio()`
- `cambiar_precio()`

Además, el método `cambiar_precio()` valida que el nuevo precio sea mayor que cero antes de realizar la actualización.

---

## Método utilizado para demostrar polimorfismo

El polimorfismo se demuestra mediante el método:

```python
mostrar_informacion()
```

Este método se encuentra definido en la clase Producto y es sobrescrito en las clases Platillo y Bebida.

Cuando la clase Restaurante recorre la lista de productos y ejecuta:

```python
producto.mostrar_informacion()
```

cada objeto muestra información diferente dependiendo de su tipo, demostrando que un mismo método puede tener distintos comportamientos.

---

## Reflexión

Aplicar principios de Programación Orientada a Objetos en proyectos Python modulares permite crear programas más organizados, reutilizables y fáciles de mantener.

La herencia ayuda a evitar la repetición de código, la encapsulación permite proteger información importante y el polimorfismo facilita trabajar con diferentes objetos utilizando métodos comunes. Estos principios permiten desarrollar sistemas más estructurados y preparados para futuras ampliaciones.