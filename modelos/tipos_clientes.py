"""
Módulo de especializaciones de clientes.
Define los diferentes tipos de clientes mediante Herencia y Polimorfismo.
"""

from modelos.cliente import Cliente

class ClienteRegular(Cliente):
    """
    Representa a un cliente estándar con beneficios base.
    """

    def __init__(self, id_cliente, nombre, email, telefono, direccion):
        """Inicializa un cliente regular usando el constructor del padre."""
        super().__init__(id_cliente, nombre, email, telefono, direccion)

    def mostrar_detalle(self):
        """Implementación polimórfica para mostrar datos del cliente regular."""
        return f"CLIENTE REGULAR: {self.nombre} | Comuna: {self.direccion.comuna}"


class ClientePremium(Cliente):
    """
    Cliente con sistema de puntos y beneficios adicionales.
    """

    def __init__(self, id_cliente, nombre, email, telefono, direccion, puntos=0):
        """Inicializa un cliente premium añadiendo el atributo puntos."""
        super().__init__(id_cliente, nombre, email, telefono, direccion)
        self.puntos = puntos

    def mostrar_detalle(self):
        """Implementación polimórfica para mostrar puntos del cliente premium."""
        return f"CLIENTE PREMIUM ⭐: {self.nombre} | Puntos: {self.puntos}"

    def __str__(self):
        """Extiende la representación en cadena para incluir puntos."""
        return super().__str__() + f" | Puntos: {self.puntos}"


class ClienteCorporativo(Cliente):
    """
    Cliente de tipo empresa con un ejecutivo asignado.
    """

    def __init__(self, id_cliente, nombre, email, telefono, direccion, ejecutivo):
        """Inicializa un cliente corporativo añadiendo el nombre del ejecutivo."""
        super().__init__(id_cliente, nombre, email, telefono, direccion)
        self.ejecutivo = ejecutivo

    def mostrar_detalle(self):
        """Implementación polimórfica para mostrar el ejecutivo asignado."""
        return f"CLIENTE CORPORATIVO 🏢: {self.nombre} | Ejecutivo: {self.ejecutivo}"

    def __str__(self):
        """Extiende la representación en cadena para incluir al ejecutivo."""
        return super().__str__() + f" | Ejecutivo: {self.ejecutivo}"