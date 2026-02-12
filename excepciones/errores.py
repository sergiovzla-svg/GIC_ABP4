"""
Módulo que define las excepciones personalizadas del sistema GIC.
"""

class GestionClientesError(Exception):
    """Clase base para todas las excepciones del sistema GIC."""

class ValidationError(GestionClientesError):
    """Se lanza cuando un dato no cumple con el formato (Email, Teléfono, etc)."""
    def __init__(self, mensaje, campo=None):
        self.campo = campo
        super().__init__(f"Error en el campo '{campo}': {mensaje}" if campo else mensaje)

class ClienteNoEncontradoError(GestionClientesError):
    """Se lanza cuando se busca un ID que no existe en el sistema."""
    def __init__(self, id_cliente):
        super().__init__(f"No se encontró ningún cliente con el ID: {id_cliente}")

class DatosPersistenciaError(GestionClientesError):
    """Se lanza cuando hay problemas al leer o escribir el archivo JSON."""

class CancelacionProcesoError(GestionClientesError):
    """Se lanza cuando el usuario decide cancelar una operación en curso."""