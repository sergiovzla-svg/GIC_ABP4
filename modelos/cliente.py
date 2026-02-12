"""Módulo que define la estructura base y composición de Clientes."""
from abc import ABC, abstractmethod

class Direccion:
    """Clase para la composición de dirección en Cliente."""
    def __init__(self, calle_num, comuna, ciudad, pais):
        self.calle_num = calle_num
        self.comuna = comuna
        self.ciudad = ciudad
        self.pais = pais

    def __str__(self):
        return f"{self.calle_num}, {self.comuna}, {self.ciudad}, {self.pais}"

class Cliente(ABC):
    """Clase base abstracta con encapsulamiento y propiedades."""
    def __init__(self, id_cliente, nombre, email, telefono, direccion):
        self._id_cliente = id_cliente
        self.nombre = nombre
        self.email = email
        self._telefono = telefono
        self.direccion = direccion

    @property
    def id_cliente(self):
        return self._id_cliente

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, nuevo_tel):
        """Permite actualizar el teléfono de forma controlada."""
        self._telefono = nuevo_tel

    @abstractmethod
    def mostrar_detalle(self):
        pass

    def __str__(self):
        return f"[{self._id_cliente}] {self.nombre} | Email: {self.email}"