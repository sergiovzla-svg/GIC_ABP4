# Guía de Exportación CSV - Sistema GIC

## 🚀 Cómo Usar la Exportación CSV

### Acceder a la Funcionalidad

1. Ejecuta el programa principal:
   ```bash
   python main.py
   ```

2. Selecciona la **Opción 6: Exportar a CSV** del menú principal

3. Elige una de las opciones de exportación:
   - **1**: Exportar todos los clientes
   - **2**: Solo Clientes Regulares
   - **3**: Solo Clientes Premium
   - **4**: Solo Clientes Corporativos
   - **5**: Volver al menú

### Nombres de Archivos Generados

Los archivos se generan automáticamente con el siguiente formato:

- **Todos los clientes**: `clientes_export_YYYYMMDD_HHMMSS.csv`
- **Por tipo**: `clientes_[tipo]_YYYYMMDD_HHMMSS.csv`
  - Ejemplo: `clientes_premium_20260211_143256.csv`

### Estructura del CSV

El archivo CSV exportado incluye estas columnas:

```
ID, Nombre, Email, Teléfono, Tipo, Calle y Número, Comuna, Ciudad, País, Puntos, Ejecutivo
```

**Nota importante**: 
- La columna **Puntos** solo tendrá valor para Clientes Premium
- La columna **Ejecutivo** solo tendrá valor para Clientes Corporativos
- Para Clientes Regulares, ambas columnas estarán vacías

### Ejemplo de Archivo Exportado

```csv
ID,Nombre,Email,Teléfono,Tipo,Calle y Número,Comuna,Ciudad,País,Puntos,Ejecutivo
1,SV Regular,lkjsdf@sdf.cl,+56998378437,Regular,alskdjfa 123,CCP,Concep,Chile,,
2,SV Premium,asdfs@sdf.cl,+56998378431,Premium,sdfa 1235,Laja,Laja,Chile,50,
3,SV Corpora,sdfsdf@sdf.cl,+569968378743,Corporativo,asdf 123,Renga,Santiago,Chile,,Nolberto
```

### Compatibilidad

- ✅ Compatible con Microsoft Excel
- ✅ Compatible con Google Sheets
- ✅ Compatible con LibreOffice Calc
- ✅ Encoding UTF-8 con BOM para caracteres especiales (tildes, ñ, etc.)

### Uso Programático

También puedes usar el módulo directamente en tu código:

```python
from servicios.exportador_csv import ExportadorCSV
from servicios.gestor_datos import GestorDatos

# Cargar clientes
clientes = GestorDatos.cargar_clientes()

# Exportar todos
archivo = ExportadorCSV.exportar_clientes(clientes)
print(f"Archivo generado: {archivo}")

# Exportar solo Premium
from modelos.tipos_clientes import ClientePremium
archivo_premium = ExportadorCSV.exportar_por_tipo(clientes, ClientePremium)
```

## 🛠️ Ejecutar Tests

Para verificar que la funcionalidad funcione correctamente:

```bash
python -m unittest tests.test_exportador_csv -v
```

## ⚠️ Precauciones Importantes

> **ATENCIÓN**: El sistema maneja correctamente dos campos específicos por tipo de cliente:
> 
> - 📊 **Puntos**: Campo numérico exclusivo de Clientes Premium
> - 👔 **Ejecutivo**: Campo de texto exclusivo de Clientes Corporativos
> 
> Asegúrate al importar datos de respetar esta estructura.

## 📊 Casos de Uso Comunes

### 1. Backup de Datos
Exporta todos los clientes antes de hacer cambios importantes:
```
Opción 6 → Opción 1
```

### 2. Análisis de Marketing
Exporta solo clientes Premium para campañas específicas:
```
Opción 6 → Opción 3
```

### 3. Reporte para Ejecutivos
Exporta clientes corporativos con su ejecutivo asignado:
```
Opción 6 → Opción 4
```

### 4. Migración de Datos
Exporta todos los datos para importar en otro sistema:
```
Opción 6 → Opción 1
```

---