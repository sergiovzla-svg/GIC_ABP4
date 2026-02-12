# Sistema GIC - Gestión Integral de Clientes

## 📋 Descripción

Sistema de gestión de clientes desarrollado para **SolutionTech**, que permite administrar diferentes tipos de clientes (Regular, Premium y Corporativo) con funcionalidades completas de CRUD, validación de datos, búsqueda avanzada y exportación a CSV.

---

## 🎯 Características Principales

✅ **Gestión completa de clientes** (Crear, Leer, Actualizar, Eliminar)  
✅ **Tres tipos de clientes** con características específicas  
✅ **Validación de datos** (email, teléfono, puntos)  
✅ **Persistencia en JSON** con carga y guardado automático  
✅ **Búsqueda avanzada** por nombre, email, tipo y ciudad  
✅ **Exportación a CSV** con filtros por tipo  
✅ **Manejo robusto de excepciones** personalizadas  
✅ **Suite completa de tests unitarios**  

---

## 🏗️ Estructura del Proyecto

```
GIC_ABP4/
│
├── main.py                      # Programa principal con menú interactivo
├── datos_clientes.json          # Almacenamiento de datos (auto-generado)
│
├── modelos/                     # Modelos de datos
│   ├── cliente.py              # Clase base abstracta Cliente y Direccion
│   └── tipos_clientes.py       # ClienteRegular, ClientePremium, ClienteCorporativo
│
├── servicios/                   # Lógica de negocio
│   ├── gestor_datos.py         # Persistencia JSON
│   ├── validador.py            # Validaciones de datos
│   └── exportador_csv.py       # Exportación a CSV
│
├── excepciones/                 # Excepciones personalizadas
│   └── errores.py              # ValidationError, ClienteNoEncontradoError, etc.
│
├── tests/                       # Pruebas unitarias
│   ├── test_modelos.py
│   ├── test_validador.py
│   ├── test_gestor_datos.py
│   └── test_exportador_csv.py
│
├── diagrama_clases.puml         # Diagrama UML (PlantUML)
├── diagrama_clases_ascii.txt    # Diagrama UML (versión ASCII)
├── DIAGRAMA_UML.md              # Guía de visualización del diagrama
├── POO_Y_ESCALABILIDAD.md       # Guía educativa de POO
└── GUIA_EXPORTACION_CSV.md      # Guía de exportación CSV
```

---

## 👥 Tipos de Clientes

### 1. Cliente Regular
Cliente estándar con información básica.

**Campos:**
- ID, Nombre, Email, Teléfono, Dirección

### 2. Cliente Premium ⭐
Cliente con sistema de puntos acumulables.

**Campos adicionales:**
- `puntos` (int): Puntos de lealtad del cliente

### 3. Cliente Corporativo 🏢
Cliente empresarial con ejecutivo asignado.

**Campos adicionales:**
- `ejecutivo` (str): Nombre del ejecutivo a cargo

---

## 🚀 Cómo Usar

### Ejecutar el Programa

```bash
python main.py
```

### Menú Principal

```
1. Agregar Nuevo Cliente
2. Listar Todos los Clientes
3. Editar Cliente (Modificar)
4. Eliminar Cliente
5. Buscar Clientes
6. Exportar a CSV
7. Guardar y Salir
```

### Agregar un Cliente

1. Selecciona la opción **1**
2. Elige el tipo de cliente (1-Regular, 2-Premium, 3-Corporativo)
3. Ingresa los datos solicitados
4. El sistema valida automáticamente los datos

### Buscar Clientes

La opción **5** ofrece búsqueda avanzada:
- Por nombre (búsqueda parcial)
- Por email (búsqueda parcial)
- Por tipo de cliente
- Por ciudad

### Exportar a CSV

La opción **6** permite:
- Exportar todos los clientes
- Exportar solo un tipo específico
- Genera archivos con timestamp automático

Ver [`GUIA_EXPORTACION_CSV.md`](file:///c:/Dev/ABP4/GIC_ABP4/GUIA_EXPORTACION_CSV.md) para más detalles.

---

## ✅ Validaciones Implementadas

### Email
- Formato válido con `@` y dominio
- No permite espacios ni caracteres especiales no válidos

**Ejemplo válido**: `usuario@empresa.com`

### Teléfono
- Formato internacional con `+` y código de país
- Mínimo 10 dígitos, máximo 15

**Ejemplo válido**: `+56912345678`

### Nombre
- Mínimo 2 caracteres
- Solo letras y espacios

### Puntos (solo Premium)
- Debe ser un número entero positivo
- No negativo

---

## ↩️ Cómo Cancelar una Operación

En cualquier momento que el sistema solicite un dato (Nombre, Email, etc.) o una selección, puedes cancelar la operación actual escribiendo:

- **X**
- **CANCELAR**

Esto te devolverá inmediatamente al menú principal o al paso anterior, sin guardar los cambios en curso.

---

## 🧪 Tests

### Ejecutar todos los tests:
```bash
python -m unittest discover tests -v
```

### Ejecutar tests específicos:
```bash
# Tests de validación
python -m unittest tests.test_validador -v

# Tests de modelos
python -m unittest tests.test_modelos -v

# Tests de persistencia
python -m unittest tests.test_gestor_datos -v

# Tests de exportación CSV
python -m unittest tests.test_exportador_csv -v
```

Ver [`tests/README.md`](file:///c:/Dev/ABP4/GIC_ABP4/tests/README.md) para más opciones.

---

## 💾 Persistencia de Datos

Los datos se guardan automáticamente en formato JSON:

```json
[
    {
        "id": 1,
        "nombre": "Juan Pérez",
        "email": "juan@example.com",
        "telefono": "+56912345678",
        "tipo": "ClienteRegular",
        "direccion": {
            "calle_num": "Av. Principal 123",
            "comuna": "Santiago Centro",
            "ciudad": "Santiago",
            "pais": "Chile"
        }
    }
]
```

### Carga y Guardado

- **Carga automática** al iniciar el programa
- **Guardado manual** al seleccionar "Guardar y Salir" (opción 7)
- **Protección ante errores** con excepciones personalizadas

---

## 🛡️ Manejo de Excepciones

El sistema incluye excepciones personalizadas:

### `ValidationError`
Se lanza cuando los datos no cumplen con las validaciones.

**Ejemplo:**
```python
raise ValidationError("Email inválido", "email")
```

### `ClienteNoEncontradoError`
Se lanza cuando no se encuentra un cliente por ID.

### `DatosPersistenciaError`
Se lanza cuando hay problemas al leer/escribir archivos.

---

## 📊 Conceptos de POO Implementados

- ✅ **Clases y Objetos**
- ✅ **Herencia** (ClienteRegular, Premium, Corporativo heredan de Cliente)
- ✅ **Polimorfismo** (método `mostrar_detalle()`)
- ✅ **Encapsulamiento** (atributos privados con `_`)
- ✅ **Abstracción** (clase abstracta Cliente con ABC)
- ✅ **Composición** (Cliente contiene una Dirección)
- ✅ **Propiedades** (`@property` para id_cliente y telefono)
- ✅ **Excepciones personalizadas**

---

## 📖 Ejemplos de Uso

### Crear un Cliente Premium programáticamente

```python
from modelos.cliente import Direccion
from modelos.tipos_clientes import ClientePremium

direccion = Direccion(
    "Av. Libertador 456",
    "Providencia",
    "Santiago",
    "Chile"
)

cliente = ClientePremium(
    id_cliente=1,
    nombre="María López",
    email="maria@example.com",
    telefono="+56987654321",
    direccion=direccion,
    puntos=150
)

print(cliente.mostrar_detalle())
# Output: CLIENTE PREMIUM ⭐: María López | Puntos: 150
```

### Validar datos

```python
from servicios.validador import Validador

try:
    email = Validador.validar_email("usuario@ejemplo.com")
    print(f"Email válido: {email}")
except ValidationError as e:
    print(f"Error: {e}")
```

### Exportar a CSV

```python
from servicios.exportador_csv import ExportadorCSV
from servicios.gestor_datos import GestorDatos

clientes = GestorDatos.cargar_clientes()
archivo = ExportadorCSV.exportar_clientes(clientes)
print(f"Exportado a: {archivo}")
```

---

## 🔧 Requisitos

- **Python 3.7+**
- No requiere dependencias externas (solo biblioteca estándar)

### Opcional (para desarrollo):
```bash
pip install coverage  # Para cobertura de tests
```

---

## 📝 Archivos de Datos

### `datos_clientes.json`
Archivo principal de almacenamiento (auto-generado).

### Archivos CSV exportados
Se generan con formato: `clientes_export_YYYYMMDD_HHMMSS.csv`

---

## 🎓 Conceptos Educativos

Este proyecto fue diseñado como material educativo e implementa:

1. **Programación Orientada a Objetos (POO)**
2. **Manejo de archivos** (JSON y CSV)
3. **Validación de datos**
4. **Testing con unittest**
5. **Manejo de excepciones**
6. **Modularización** y organización de código
7. **Documentación** con docstrings

---

## 📞 Soporte

Para más información sobre funcionalidades específicas:
- **Diagrama de Clases UML**: Ver [`DIAGRAMA_UML.md`](file:///c:/Dev/ABP4/GIC_ABP4/DIAGRAMA_UML.md) 📐
- **Programación Orientada a Objetos**: Ver [`POO_Y_ESCALABILIDAD.md`](file:///c:/Dev/ABP4/GIC_ABP4/POO_Y_ESCALABILIDAD.md) 📚
- **Exportación CSV**: Ver [`GUIA_EXPORTACION_CSV.md`](file:///c:/Dev/ABP4/GIC_ABP4/GUIA_EXPORTACION_CSV.md)
- **Tests**: Ver [`tests/README.md`](file:///c:/Dev/ABP4/GIC_ABP4/tests/README.md)

---

## 📜 Licencia

Proyecto educativo desarrollado para SolutionTech.

---

**Versión:** 1.1  
**Última actualización:** 2026-02-11  
**Funcionalidad reciente:** Exportación a CSV
