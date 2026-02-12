# Diagrama de Clases UML - Sistema GIC

Este documento explica el diagrama de clases UML del Sistema de Gestión Integral de Clientes (GIC).

---

## 📁 Archivos del Diagrama

- **[`diagrama_clases.puml`](file:///c:/Dev/ABP4/GIC_ABP4/diagrama_clases.puml)** - Archivo PlantUML (formato estándar)

---

## 🔍 Cómo Visualizar el Diagrama

### Opción 1: Visual Studio Code (Recomendado)

1. Instala la extensión **PlantUML** en VS Code:
   - Abre VS Code
   - Ve a Extensiones (Ctrl+Shift+X)
   - Busca "PlantUML" (por jebbs)
   - Instala la extensión

2. Abre el archivo `diagrama_clases.puml`

3. Presiona **Alt+D** para ver el preview del diagrama

### Opción 2: Online (Sin instalación)

1. Ve a https://www.planttext.com/ o https://plantuml.com/plantuml

2. Copia y pega el contenido de `diagrama_clases.puml`

3. El diagrama se genera automáticamente

### Opción 3: Exportar a imagen

Con la extensión de VS Code instalada:
- Clic derecho en el archivo `.puml`
- Selecciona "Export Current Diagram" 
- Elige formato (PNG, SVG, PDF)

---

## 📊 Estructura del Diagrama

El diagrama está organizado en **3 paquetes principales**:

### 🔷 Package: `modelos`

Contiene la jerarquía de clases de clientes y la clase Dirección.

#### Clase Abstracta: `Cliente` (ABC)

```
Cliente (Abstract)
├─ Atributos Privados:
│  ├─ _id_cliente: int
│  └─ _telefono: str
├─ Atributos Públicos:
│  ├─ nombre: str
│  ├─ email: str
│  └─ direccion: Direccion
├─ Propiedades:
│  ├─ @property id_cliente() → int (solo lectura)
│  └─ @property telefono() → str (lectura/escritura)
└─ Métodos:
   ├─ @abstractmethod mostrar_detalle() → str
   └─ __str__() → str
```

#### Clases Derivadas:

**ClienteRegular**
- Hereda todo de `Cliente`
- Sin atributos adicionales
- Implementa `mostrar_detalle()`

**ClientePremium** ⭐
- Hereda de `Cliente`
- Atributo adicional: `puntos: int`
- Implementa `mostrar_detalle()` y sobrescribe `__str__()`

**ClienteCorporativo** 🏢
- Hereda de `Cliente`
- Atributo adicional: `ejecutivo: str`
- Implementa `mostrar_detalle()` y sobrescribe `__str__()`

#### Clase: `Direccion`

```
Direccion
├─ Atributos:
│  ├─ calle_num: str
│  ├─ comuna: str
│  ├─ ciudad: str
│  └─ pais: str
└─ Métodos:
   └─ __str__() → str
```

---

### 🔷 Package: `servicios`

Clases de lógica de negocio (todas con métodos estáticos).

#### `Validador` (Static)

```
Validador
└─ Métodos Estáticos:
   ├─ validar_nombre(nombre: str) → str
   ├─ validar_email(email: str) → str
   ├─ validar_telefono(telefono: str) → str
   └─ validar_puntos(puntos: str) → int
```

#### `GestorDatos` (Static)

```
GestorDatos
├─ Constante:
│  └─ ARCHIVO = "datos_clientes.json"
└─ Métodos Estáticos:
   ├─ guardar_clientes(lista_clientes: list) → None
   └─ cargar_clientes() → list
```

#### `ExportadorCSV` (Static)

```
ExportadorCSV
└─ Métodos Estáticos:
   ├─ exportar_clientes(lista_clientes: list, 
   │                     nombre_archivo: str = None) → str
   └─ exportar_por_tipo(lista_clientes: list,
                         tipo_clase: type,
                         nombre_archivo: str = None) → str
```

---

### 🔷 Package: `excepciones`

Excepciones personalizadas del sistema.

```
ValidationError
├─ mensaje: str
├─ campo: str
└─ __str__() → str

ClienteNoEncontradoError
├─ id_cliente: int
└─ __str__() → str

DatosPersistenciaError
├─ mensaje: str
└─ __str__() → str
```

---

## 🔗 Relaciones en el Diagrama

### Herencia (Inheritance) ◁─────

```
        Cliente (abstracta)
           △
           │
    ┌──────┼──────┐
    │      │      │
Regular Premium Corporate
```

**Notación UML**: Flecha con triángulo vacío apuntando al padre

**Significado**: "ES-UN" (is-a)
- ClienteRegular ES-UN Cliente
- ClientePremium ES-UN Cliente
- ClienteCorporativo ES-UN Cliente

---

### Composición (Composition) ◆─────

```
Cliente ◆───── Direccion
```

**Notación UML**: Rombo relleno en el contenedor

**Significado**: "TIENE-UN" (has-a) con pertenencia fuerte
- Cliente TIENE-UNA Dirección
- Si se elimina el Cliente, se elimina la Dirección
- La Dirección no puede existir sin un Cliente

---

### Dependencia (Dependency) ┄┄┄▷

```
GestorDatos ┄┄┄▷ Cliente
                  (uses)

ExportadorCSV ┄┄┄▷ ClientePremium
                    (uses)

Validador ┄┄┄▷ ValidationError
               (throws)
```

**Notación UML**: Flecha punteada

**Significado**: "USA" (uses)
- GestorDatos usa/crea objetos Cliente
- ExportadorCSV usa ClientePremium y ClienteCorporativo
- Validador lanza excepciones ValidationError

---

## 📖 Interpretación del Diagrama

### Conceptos de POO Implementados

#### 1. **Abstracción** 🎨
- `Cliente` es una clase abstracta (ABC)
- Define el "contrato" que todas las clases hijas deben cumplir
- Métodos abstractos obligan a las subclases a implementarlos

#### 2. **Herencia** 🧬
- Jerarquía de 3 niveles: Cliente → [Regular, Premium, Corporativo]
- Reutilización de código común (nombre, email, etc.)
- Especialización en subclases (puntos, ejecutivo)

#### 3. **Encapsulamiento** 🔒
- Atributos privados: `_id_cliente`, `_telefono`
- Acceso controlado vía propiedades `@property`
- Protección de datos sensibles

#### 4. **Polimorfismo** 🎭
- Método `mostrar_detalle()` implementado diferente en cada clase
- Permite tratar objetos de diferentes tipos de manera uniforme

#### 5. **Composición** 🧩
- Cliente contiene (compone) un objeto Direccion
- Relación "tiene-un" en vez de "es-un"
- Favorece reutilización sobre herencia múltiple

---

## 🎯 Patrones de Diseño Aplicados

### Pattern: Template Method
- `Cliente` define la estructura base
- Subclases implementan `mostrar_detalle()` con su propia lógica

### Pattern: Strategy (implícito)
- Diferentes validaciones en `Validador`
- Diferentes exportaciones en `ExportadorCSV`

### Pattern: Data Access Object (DAO)
- `GestorDatos` encapsula toda la lógica de persistencia
- Separa lógica de negocio de almacenamiento

---

## 📐 Notación UML Usada

| Símbolo | Significado | Ejemplo |
|---------|-------------|---------|
| `△` | Herencia | ClienteRegular △─ Cliente |
| `◆` | Composición | Cliente ◆─ Direccion |
| `◇` | Agregación | (no usado) |
| `┄▷` | Dependencia | Validador ┄▷ ValidationError |
| `+` | Público | +nombre: str |
| `-` | Privado | -_id_cliente: int |
| `#` | Protegido | (no usado) |
| `{abstract}` | Método abstracto | {abstract} mostrar_detalle() |
| `<<static>>` | Clase estática | <<static>> Validador |
| `<<property>>` | Propiedad Python | <<property>> id_cliente() |

---

## 🚀 Extensibilidad del Diseño

### Fácil agregar nuevos tipos de cliente:

```
              Cliente
                 △
                 │
    ┌────────────┼────────────┬────────────┐
    │            │            │            │
Regular      Premium    Corporativo    Estudiante ← NUEVO
                                          VIP ← NUEVO
```

Solo requiere:
1. Crear nueva clase que herede de `Cliente`
2. Implementar `mostrar_detalle()`
3. ¡Listo! Todo el sistema funciona automáticamente

### Fácil cambiar persistencia:

```
Crear interfaz abstracta RepositorioClientes:
    ├─ RepositorioJSON (actual)
    ├─ RepositorioDB ← NUEVO
    └─ RepositorioCloud ← NUEVO
```

---

## 💡 Beneficios del Diseño

✅ **Mantenible**: Cambios localizados en clases específicas  
✅ **Extensible**: Nuevas funcionalidades sin romper existentes  
✅ **Reutilizable**: Componentes independientes y reutilizables  
✅ **Testeable**: Cada clase se puede probar aisladamente  
✅ **Escalable**: Crece orgánicamente sin refactorización masiva  

---

## 📚 Referencias

- **PlantUML Oficial**: https://plantuml.com/
- **UML Class Diagrams**: https://www.uml-diagrams.org/class-diagrams-overview.html
- **VS Code PlantUML**: https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml

---

**Ver también**:
- [`POO_Y_ESCALABILIDAD.md`](file:///c:/Dev/ABP4/GIC_ABP4/POO_Y_ESCALABILIDAD.md) - Explicación detallada de los conceptos POO
- [`README.md`](file:///c:/Dev/ABP4/GIC_ABP4/README.md) - Documentación general del sistema
