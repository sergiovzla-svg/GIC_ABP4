"""
Tests para el módulo de exportación CSV.
"""

import unittest
import os
import csv
from modelos.cliente import Direccion
from modelos.tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo
from servicios.exportador_csv import ExportadorCSV
from excepciones.errores import DatosPersistenciaError


class TestExportadorCSV(unittest.TestCase):
    """Tests para el ExportadorCSV."""
    
    def setUp(self):
        """Prepara datos de prueba."""
        dir1 = Direccion("Av. Principal 123", "Santiago Centro", "Santiago", "Chile")
        dir2 = Direccion("Calle 456", "Providencia", "Santiago", "Chile")
        dir3 = Direccion("Av. Corporativa 789", "Las Condes", "Santiago", "Chile")
        
        self.clientes = [
            ClienteRegular(1, "Juan Pérez", "juan@example.com", "+56912345678", dir1),
            ClientePremium(2, "María López", "maria@example.com", "+56987654321", dir2, 150),
            ClienteCorporativo(3, "TechCorp SA", "info@techcorp.com", "+56911111111", dir3, "Ana García")
        ]
        
        self.archivo_test = "test_export.csv"
    
    def tearDown(self):
        """Limpia archivos de prueba."""
        if os.path.exists(self.archivo_test):
            os.remove(self.archivo_test)
        
        # Limpiar archivos generados automáticamente
        for archivo in os.listdir('.'):
            if archivo.startswith('clientes_') and archivo.endswith('.csv'):
                os.remove(archivo)
    
    def test_exportar_todos_los_clientes(self):
        """Verifica que se exporten todos los clientes correctamente."""
        archivo = ExportadorCSV.exportar_clientes(self.clientes, self.archivo_test)
        
        self.assertTrue(os.path.exists(archivo))
        
        with open(archivo, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            filas = list(reader)
            
            # Verificar cantidad de registros
            self.assertEqual(len(filas), 3)
            
            # Verificar Cliente Regular
            self.assertEqual(filas[0]['Nombre'], "Juan Pérez")
            self.assertEqual(filas[0]['Tipo'], "Regular")
            self.assertEqual(filas[0]['Puntos'], '')
            self.assertEqual(filas[0]['Ejecutivo'], '')
            
            # Verificar Cliente Premium (con puntos)
            self.assertEqual(filas[1]['Nombre'], "María López")
            self.assertEqual(filas[1]['Tipo'], "Premium")
            self.assertEqual(filas[1]['Puntos'], '150')
            self.assertEqual(filas[1]['Ejecutivo'], '')
            
            # Verificar Cliente Corporativo (con ejecutivo)
            self.assertEqual(filas[2]['Nombre'], "TechCorp SA")
            self.assertEqual(filas[2]['Tipo'], "Corporativo")
            self.assertEqual(filas[2]['Puntos'], '')
            self.assertEqual(filas[2]['Ejecutivo'], "Ana García")
    
    def test_exportar_por_tipo(self):
        """Verifica que se filtren correctamente los clientes por tipo."""
        archivo = ExportadorCSV.exportar_por_tipo(
            self.clientes, ClientePremium, self.archivo_test
        )
        
        self.assertTrue(os.path.exists(archivo))
        
        with open(archivo, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            filas = list(reader)
            
            # Solo debe haber un cliente Premium
            self.assertEqual(len(filas), 1)
            self.assertEqual(filas[0]['Tipo'], "Premium")
            self.assertEqual(filas[0]['Nombre'], "María López")
    
    def test_nombre_archivo_automatico(self):
        """Verifica que se genere un nombre de archivo automático."""
        archivo = ExportadorCSV.exportar_clientes(self.clientes)
        
        self.assertTrue(os.path.exists(archivo))
        self.assertTrue(archivo.startswith("clientes_export_"))
        self.assertTrue(archivo.endswith(".csv"))
    
    def test_agregar_extension_csv(self):
        """Verifica que se agregue la extensión .csv si no está presente."""
        archivo = ExportadorCSV.exportar_clientes(self.clientes, "test_sin_extension")
        
        self.assertTrue(archivo.endswith(".csv"))
        self.assertTrue(os.path.exists(archivo))


if __name__ == '__main__':
    unittest.main()
