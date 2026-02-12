# Tests para el proyecto GIC_ABP4

Este directorio contiene las pruebas unitarias del proyecto.

## Estructura

- `test_validador.py` - Pruebas para el módulo de validaciones
- `test_modelos.py` - Pruebas para los modelos de clientes
- `test_gestor_datos.py` - Pruebas para la persistencia de datos

## Ejecutar las pruebas

### Ejecutar todas las pruebas:
```bash
python -m unittest discover tests
```

### Ejecutar un archivo específico:
```bash
python -m unittest tests.test_validador
python -m unittest tests.test_modelos
python -m unittest tests.test_gestor_datos
```

### Ejecutar con verbose:
```bash
python -m unittest discover tests -v
```

### Ejecutar una clase específica:
```bash
python -m unittest tests.test_validador.TestValidadorEmail
```

### Ejecutar un test específico:
```bash
python -m unittest tests.test_validador.TestValidadorEmail.test_email_valido_simple
```

## Cobertura

Para ejecutar con cobertura (requiere `coverage`):
```bash
pip install coverage
coverage run -m unittest discover tests
coverage report
coverage html  # Genera reporte HTML en htmlcov/
```
