"""
Pruebas unitarias para GestorDatos.

Verifica la correcta serialización/deserialización de clientes en JSON.
"""

import unittest
import sys
import os
import json
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from servicios.gestor_datos import GestorDatos
from modelos.cliente import Direccion
from modelos.tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo
from excepciones.errores import DatosPersistenciaError


class TestGestorDatos(unittest.TestCase):
    """Pruebas para GestorDatos"""
    
    def setUp(self):
        """Crear archivo temporal para pruebas"""
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        self.temp_file.close()
        # Guardar el archivo original y cambiarlo temporalmente
        self.archivo_original = GestorDatos.ARCHIVO
        GestorDatos.ARCHIVO = self.temp_file.name
        
        # Crear clientes de ejemplo
        dir1 = Direccion("Calle 1", "Centro", "Santiago", "Chile")
        dir2 = Direccion("Calle 2", "Norte", "Concepción", "Chile")
        dir3 = Direccion("Calle 3", "Sur", "Valparaíso", "Chile")
        
        self.clientes = [
            ClienteRegular(1, "Juan Pérez", "juan@email.com", "+56911111111", dir1),
            ClientePremium(2, "María García", "maria@email.com", "+56922222222", dir2, 150),
            ClienteCorporativo(3, "TechCorp", "info@tech.cl", "+56933333333", dir3, "Roberto")
        ]
    
    def tearDown(self):
        """Limpiar después de las pruebas"""
        # Restaurar el archivo original
        GestorDatos.ARCHIVO = self.archivo_original
        # Eliminar archivo temporal
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)
    
    def test_guardar_clientes(self):
        """Guardar clientes debe crear archivo JSON válido"""
        GestorDatos.guardar_clientes(self.clientes)
        
        # Verificar que el archivo existe
        self.assertTrue(os.path.exists(self.temp_file.name))
        
        # Verificar que el contenido es JSON válido
        with open(self.temp_file.name, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        
        # Debe haber 3 clientes
        self.assertEqual(len(datos), 3)
    
    def test_cargar_clientes(self):
        """Cargar clientes debe reconstruir los objetos correctamente"""
        # Primero guardamos
        GestorDatos.guardar_clientes(self.clientes)
        
        # Luego cargamos
        clientes_cargados = GestorDatos.cargar_clientes()
        
        # Verificar que se cargaron todos
        self.assertEqual(len(clientes_cargados), 3)
        
        # Verificar tipos
        self.assertIsInstance(clientes_cargados[0], ClienteRegular)
        self.assertIsInstance(clientes_cargados[1], ClientePremium)
        self.assertIsInstance(clientes_cargados[2], ClienteCorporativo)
        
        # Verificar datos básicos
        self.assertEqual(clientes_cargados[0].nombre, "Juan Pérez")
        self.assertEqual(clientes_cargados[1].puntos, 150)
        self.assertEqual(clientes_cargados[2].ejecutivo, "Roberto")
    
    def test_cargar_archivo_inexistente(self):
        """Cargar desde archivo inexistente debe retornar lista vacía"""
        # Asegurarse de que no existe
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)
        
        clientes = GestorDatos.cargar_clientes()
        self.assertEqual(clientes, [])
    
    def test_guardar_json_formato_correcto(self):
        """El JSON guardado debe tener la estructura esperada"""
        GestorDatos.guardar_clientes(self.clientes)
        
        with open(self.temp_file.name, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        
        # Verificar estructura del primer cliente (Regular)
        c1 = datos[0]
        self.assertEqual(c1["id"], 1)
        self.assertEqual(c1["nombre"], "Juan Pérez")
        self.assertEqual(c1["tipo"], "ClienteRegular")
        self.assertIn("direccion", c1)
        self.assertEqual(c1["direccion"]["ciudad"], "Santiago")
        
        # Verificar que Premium tiene puntos
        c2 = datos[1]
        self.assertIn("puntos", c2)
        self.assertEqual(c2["puntos"], 150)
        
        # Verificar que Corporativo tiene ejecutivo
        c3 = datos[2]
        self.assertIn("ejecutivo", c3)
        self.assertEqual(c3["ejecutivo"], "Roberto")
    
    def test_cargar_json_malformado(self):
        """Cargar JSON malformado debe lanzar DatosPersistenciaError"""
        # Escribir JSON inválido
        with open(self.temp_file.name, 'w', encoding='utf-8') as f:
            f.write("{ esto no es JSON válido }")
        
        with self.assertRaises(DatosPersistenciaError):
            GestorDatos.cargar_clientes()
    
    def test_cargar_json_estructura_incorrecta(self):
        """Cargar JSON con estructura incorrecta debe lanzar DatosPersistenciaError"""
        # JSON válido pero sin las claves esperadas
        with open(self.temp_file.name, 'w') as f:
            json.dump([{"campo_inexistente": "valor"}], f)
        
        with self.assertRaises(DatosPersistenciaError):
            GestorDatos.cargar_clientes()
    
    def test_roundtrip_completo(self):
        """Guardar y cargar debe preservar todos los datos"""
        # Guardar
        GestorDatos.guardar_clientes(self.clientes)
        
        # Cargar
        clientes_cargados = GestorDatos.cargar_clientes()
        
        # Comparar cada cliente
        for original, cargado in zip(self.clientes, clientes_cargados):
            self.assertEqual(original.id_cliente, cargado.id_cliente)
            self.assertEqual(original.nombre, cargado.nombre)
            self.assertEqual(original.email, cargado.email)
            self.assertEqual(original.telefono, cargado.telefono)
            self.assertEqual(original.direccion.ciudad, cargado.direccion.ciudad)
            
            # Verificar atributos específicos
            if isinstance(original, ClientePremium):
                self.assertEqual(original.puntos, cargado.puntos)
            elif isinstance(original, ClienteCorporativo):
                self.assertEqual(original.ejecutivo, cargado.ejecutivo)


if __name__ == '__main__':
    unittest.main()
