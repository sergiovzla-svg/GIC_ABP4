"""
Pruebas unitarias para el módulo Validador.

Estas pruebas verifican que las validaciones funcionen correctamente
y que se lancen las excepciones apropiadas cuando los datos son inválidos.
"""

import unittest
import sys
import os

# Agregar el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from servicios.validador import Validador
from excepciones.errores import ValidationError


class TestValidadorNombre(unittest.TestCase):
    """Pruebas para validar_nombre()"""
    
    def test_nombre_valido(self):
        """Nombre válido debe retornar el nombre normalizado"""
        resultado = Validador.validar_nombre("Juan Pérez")
        self.assertEqual(resultado, "Juan Pérez")
    
    def test_nombre_con_espacios(self):
        """Nombre con espacios al inicio/fin debe normalizarse"""
        resultado = Validador.validar_nombre("  María García  ")
        self.assertEqual(resultado, "María García")
    
    def test_nombre_muy_corto(self):
        """Nombre menor a 3 caracteres debe lanzar ValidationError"""
        with self.assertRaises(ValidationError) as context:
            Validador.validar_nombre("Jo")
        self.assertIn("al menos 3 caracteres", str(context.exception))
    
    def test_nombre_vacio(self):
        """Nombre vacío debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_nombre("")
    
    def test_nombre_solo_espacios(self):
        """Nombre con solo espacios debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_nombre("   ")


class TestValidadorEmail(unittest.TestCase):
    """Pruebas para validar_email()"""
    
    def test_email_valido_simple(self):
        """Email válido simple"""
        resultado = Validador.validar_email("usuario@dominio.com")
        self.assertEqual(resultado, "usuario@dominio.com")
    
    def test_email_con_subdominios(self):
        """Email con subdominios"""
        resultado = Validador.validar_email("test@mail.example.co.uk")
        self.assertEqual(resultado, "test@mail.example.co.uk")
    
    def test_email_con_puntos_y_guiones(self):
        """Email con caracteres especiales permitidos"""
        resultado = Validador.validar_email("user.name+tag@example-domain.com")
        self.assertEqual(resultado, "user.name+tag@example-domain.com")
    
    def test_email_sin_arroba(self):
        """Email sin @ debe lanzar ValidationError"""
        with self.assertRaises(ValidationError) as context:
            Validador.validar_email("usuariodominio.com")
        self.assertIn("inválido", str(context.exception))
    
    def test_email_sin_dominio(self):
        """Email sin dominio debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_email("usuario@")
    
    def test_email_sin_usuario(self):
        """Email sin usuario debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_email("@dominio.com")
    
    def test_email_sin_extension(self):
        """Email sin extensión debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_email("usuario@dominio")


class TestValidadorTelefono(unittest.TestCase):
    """Pruebas para validar_telefono()"""
    
    def test_telefono_valido_chile(self):
        """Teléfono chileno válido"""
        resultado = Validador.validar_telefono("+56912345678")
        self.assertEqual(resultado, "+56912345678")
    
    def test_telefono_valido_internacional(self):
        """Teléfono internacional válido"""
        resultado = Validador.validar_telefono("+1234567890")
        self.assertEqual(resultado, "+1234567890")
    
    def test_telefono_sin_mas(self):
        """Teléfono sin + debe lanzar ValidationError"""
        with self.assertRaises(ValidationError) as context:
            Validador.validar_telefono("56912345678")
        self.assertIn("Debe iniciar con '+'", str(context.exception))
    
    def test_telefono_muy_corto(self):
        """Teléfono con menos de 9 dígitos debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_telefono("+1234567")
    
    def test_telefono_muy_largo(self):
        """Teléfono con más de 15 dígitos debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_telefono("+1234567890123456")
    
    def test_telefono_con_letras(self):
        """Teléfono con letras debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_telefono("+56ABC123456")


class TestValidadorDireccion(unittest.TestCase):
    """Pruebas para validar_direccion()"""
    
    def test_direccion_valida(self):
        """Dirección válida"""
        resultado = Validador.validar_direccion("Calle Principal 123")
        self.assertEqual(resultado, "Calle Principal 123")
    
    def test_direccion_con_espacios(self):
        """Dirección con espacios debe normalizarse"""
        resultado = Validador.validar_direccion("  Av. Libertad 456  ")
        self.assertEqual(resultado, "Av. Libertad 456")
    
    def test_direccion_muy_corta(self):
        """Dirección menor a 5 caracteres debe lanzar ValidationError"""
        with self.assertRaises(ValidationError) as context:
            Validador.validar_direccion("123")
        self.assertIn("demasiado corta", str(context.exception))
    
    def test_direccion_vacia(self):
        """Dirección vacía debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_direccion("")


class TestValidadorPuntos(unittest.TestCase):
    """Pruebas para validar_puntos()"""
    
    def test_puntos_validos_positivos(self):
        """Puntos positivos válidos"""
        resultado = Validador.validar_puntos("100")
        self.assertEqual(resultado, 100)
    
    def test_puntos_cero(self):
        """Cero puntos es válido"""
        resultado = Validador.validar_puntos("0")
        self.assertEqual(resultado, 0)
    
    def test_puntos_negativos(self):
        """Puntos negativos debe lanzar ValidationError"""
        with self.assertRaises(ValidationError) as context:
            Validador.validar_puntos("-10")
        self.assertIn("no pueden ser negativos", str(context.exception))
    
    def test_puntos_no_numericos(self):
        """Puntos no numéricos debe lanzar ValidationError"""
        with self.assertRaises(ValidationError) as context:
            Validador.validar_puntos("abc")
        self.assertIn("número entero", str(context.exception))
    
    def test_puntos_decimal(self):
        """Puntos decimales debe lanzar ValidationError"""
        with self.assertRaises(ValidationError):
            Validador.validar_puntos("10.5")


if __name__ == '__main__':
    unittest.main()
