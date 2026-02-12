"""
Pruebas unitarias para los modelos de clientes.

Verifica el comportamiento de las clases Cliente, Direccion y sus especializaciones.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modelos.cliente import Direccion, Cliente
from modelos.tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo


class TestDireccion(unittest.TestCase):
    """Pruebas para la clase Direccion"""
    
    def test_crear_direccion(self):
        """Crear una dirección con todos los campos"""
        dir = Direccion("Av. Principal 123", "Centro", "Concepción", "Chile")
        self.assertEqual(dir.calle_num, "Av. Principal 123")
        self.assertEqual(dir.comuna, "Centro")
        self.assertEqual(dir.ciudad, "Concepción")
        self.assertEqual(dir.pais, "Chile")
    
    def test_direccion_str(self):
        """Método __str__ de Direccion debe formatear correctamente"""
        dir = Direccion("Calle 1", "Comuna", "Ciudad", "País")
        esperado = "Calle 1, Comuna, Ciudad, País"
        self.assertEqual(str(dir), esperado)


class TestClienteRegular(unittest.TestCase):
    """Pruebas para ClienteRegular"""
    
    def setUp(self):
        """Preparar datos comunes para pruebas"""
        self.direccion = Direccion("Calle 123", "Centro", "Santiago", "Chile")
        self.cliente = ClienteRegular(
            1, "Juan Pérez", "juan@email.com", "+56912345678", self.direccion
        )
    
    def test_crear_cliente_regular(self):
        """Crear un cliente regular"""
        self.assertEqual(self.cliente.id_cliente, 1)
        self.assertEqual(self.cliente.nombre, "Juan Pérez")
        self.assertEqual(self.cliente.email, "juan@email.com")
        self.assertEqual(self.cliente.telefono, "+56912345678")
    
    def test_id_es_inmutable(self):
        """El ID debe ser de solo lectura"""
        with self.assertRaises(AttributeError):
            self.cliente.id_cliente = 999
    
    def test_telefono_puede_cambiar(self):
        """El teléfono debe poder modificarse mediante setter"""
        self.cliente.telefono = "+56987654321"
        self.assertEqual(self.cliente.telefono, "+56987654321")
    
    def test_mostrar_detalle_regular(self):
        """Método mostrar_detalle debe retornar formato correcto"""
        detalle = self.cliente.mostrar_detalle()
        self.assertIn("CLIENTE REGULAR", detalle)
        self.assertIn("Juan Pérez", detalle)
        self.assertIn("Centro", detalle)


class TestClientePremium(unittest.TestCase):
    """Pruebas para ClientePremium"""
    
    def setUp(self):
        """Preparar datos comunes para pruebas"""
        self.direccion = Direccion("Av. Libertad 456", "Norte", "Concepción", "Chile")
        self.cliente = ClientePremium(
            2, "María García", "maria@email.com", "+56911111111", 
            self.direccion, 500
        )
    
    def test_crear_cliente_premium(self):
        """Crear un cliente premium con puntos"""
        self.assertEqual(self.cliente.id_cliente, 2)
        self.assertEqual(self.cliente.nombre, "María García")
        self.assertEqual(self.cliente.puntos, 500)
    
    def test_cliente_premium_sin_puntos(self):
        """Cliente premium sin puntos especificados debe tener 0"""
        cliente = ClientePremium(
            3, "Test", "test@email.com", "+56922222222", 
            self.direccion
        )
        self.assertEqual(cliente.puntos, 0)
    
    def test_mostrar_detalle_premium(self):
        """Método mostrar_detalle debe incluir puntos"""
        detalle = self.cliente.mostrar_detalle()
        self.assertIn("PREMIUM", detalle)
        self.assertIn("María García", detalle)
        self.assertIn("500", detalle)
    
    def test_str_premium(self):
        """__str__ debe incluir puntos"""
        cliente_str = str(self.cliente)
        self.assertIn("María García", cliente_str)
        self.assertIn("500", cliente_str)


class TestClienteCorporativo(unittest.TestCase):
    """Pruebas para ClienteCorporativo"""
    
    def setUp(self):
        """Preparar datos comunes para pruebas"""
        self.direccion = Direccion("Blvd. Empresas 789", "Industrial", "Valparaíso", "Chile")
        self.cliente = ClienteCorporativo(
            3, "TechCorp SA", "info@techcorp.cl", "+56933333333", 
            self.direccion, "Roberto Sánchez"
        )
    
    def test_crear_cliente_corporativo(self):
        """Crear un cliente corporativo con ejecutivo"""
        self.assertEqual(self.cliente.id_cliente, 3)
        self.assertEqual(self.cliente.nombre, "TechCorp SA")
        self.assertEqual(self.cliente.ejecutivo, "Roberto Sánchez")
    
    def test_mostrar_detalle_corporativo(self):
        """Método mostrar_detalle debe incluir ejecutivo"""
        detalle = self.cliente.mostrar_detalle()
        self.assertIn("CORPORATIVO", detalle)
        self.assertIn("TechCorp SA", detalle)
        self.assertIn("Roberto Sánchez", detalle)
    
    def test_str_corporativo(self):
        """__str__ debe incluir ejecutivo"""
        cliente_str = str(self.cliente)
        self.assertIn("TechCorp SA", cliente_str)
        self.assertIn("Roberto Sánchez", cliente_str)


class TestPolimorfismo(unittest.TestCase):
    """Pruebas para verificar el comportamiento polimórfico"""
    
    def test_lista_mixta_de_clientes(self):
        """Diferentes tipos de clientes en una lista deben funcionar polimórficamente"""
        dir = Direccion("Calle", "Comuna", "Ciudad", "País")
        
        clientes = [
            ClienteRegular(1, "Cliente 1", "c1@email.com", "+56911111111", dir),
            ClientePremium(2, "Cliente 2", "c2@email.com", "+56922222222", dir, 100),
            ClienteCorporativo(3, "Cliente 3", "c3@email.com", "+56933333333", dir, "Ejecutivo")
        ]
        
        # Todos deben tener mostrar_detalle implementado
        for cliente in clientes:
            detalle = cliente.mostrar_detalle()
            self.assertIsInstance(detalle, str)
            self.assertGreater(len(detalle), 0)
    
    def test_isinstance_jerarquia(self):
        """Verificar que isinstance funciona con la jerarquía"""
        dir = Direccion("Calle", "Comuna", "Ciudad", "País")
        
        regular = ClienteRegular(1, "Test", "test@email.com", "+56911111111", dir)
        premium = ClientePremium(2, "Test", "test@email.com", "+56922222222", dir, 50)
        corporativo = ClienteCorporativo(3, "Test", "test@email.com", "+56933333333", dir, "Ejec")
        
        # Todos deben ser instancias de Cliente
        self.assertIsInstance(regular, Cliente)
        self.assertIsInstance(premium, Cliente)
        self.assertIsInstance(corporativo, Cliente)
        
        # Pero solo premium es ClientePremium
        self.assertIsInstance(premium, ClientePremium)
        self.assertNotIsInstance(regular, ClientePremium)
        self.assertNotIsInstance(corporativo, ClientePremium)


if __name__ == '__main__':
    unittest.main()
