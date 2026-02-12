"""
Módulo de exportación de datos a CSV.
Maneja la conversión de clientes a formato CSV con soporte para diferentes tipos.
"""

import csv
from datetime import datetime
from modelos.tipos_clientes import ClientePremium, ClienteCorporativo
from excepciones.errores import DatosPersistenciaError


class ExportadorCSV:
    """
    Servicio para exportar datos de clientes a formato CSV.
    
    Genera archivos CSV con todas las columnas necesarias para cada tipo de cliente,
    manejando correctamente los campos específicos como 'puntos' (Premium) 
    y 'ejecutivo' (Corporativo).
    """
    
    @classmethod
    def exportar_clientes(cls, lista_clientes, nombre_archivo=None):
        """
        Exporta la lista de clientes a un archivo CSV.
        
        Args:
            lista_clientes (list): Lista de objetos Cliente.
            nombre_archivo (str, optional): Nombre del archivo. 
                Si no se especifica, se genera automáticamente con timestamp.
        
        Returns:
            str: Ruta del archivo generado.
        
        Raises:
            DatosPersistenciaError: Si hay error al escribir el archivo.
        """
        if not nombre_archivo:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"clientes_export_{timestamp}.csv"
        
        # Asegurar extensión .csv
        if not nombre_archivo.endswith('.csv'):
            nombre_archivo += '.csv'
        
        try:
            with open(nombre_archivo, 'w', newline='', encoding='utf-8-sig') as archivo:
                # Definir todas las columnas posibles
                campos = [
                    'ID',
                    'Nombre',
                    'Email',
                    'Teléfono',
                    'Tipo',
                    'Calle y Número',
                    'Comuna',
                    'Ciudad',
                    'País',
                    'Puntos',        # Solo para ClientePremium
                    'Ejecutivo'      # Solo para ClienteCorporativo
                ]
                
                writer = csv.DictWriter(archivo, fieldnames=campos)
                writer.writeheader()
                
                for cliente in lista_clientes:
                    fila = {
                        'ID': cliente.id_cliente,
                        'Nombre': cliente.nombre,
                        'Email': cliente.email,
                        'Teléfono': cliente.telefono,
                        'Tipo': cliente.__class__.__name__.replace('Cliente', ''),
                        'Calle y Número': cliente.direccion.calle_num,
                        'Comuna': cliente.direccion.comuna,
                        'Ciudad': cliente.direccion.ciudad,
                        'País': cliente.direccion.pais,
                        'Puntos': '',       # Valor por defecto vacío
                        'Ejecutivo': ''     # Valor por defecto vacío
                    }
                    
                    # Agregar campos específicos según el tipo de cliente
                    if isinstance(cliente, ClientePremium):
                        fila['Puntos'] = cliente.puntos
                    elif isinstance(cliente, ClienteCorporativo):
                        fila['Ejecutivo'] = cliente.ejecutivo
                    
                    writer.writerow(fila)
            
            return nombre_archivo
        
        except IOError as e:
            raise DatosPersistenciaError(f"Error al exportar a CSV: {e}")
        except Exception as e:
            raise DatosPersistenciaError(f"Error inesperado durante exportación: {e}")
    
    @classmethod
    def exportar_por_tipo(cls, lista_clientes, tipo_clase, nombre_archivo=None):
        """
        Exporta solo clientes de un tipo específico.
        
        Args:
            lista_clientes (list): Lista de objetos Cliente.
            tipo_clase (type): Clase del tipo a filtrar (ClienteRegular, etc.).
            nombre_archivo (str, optional): Nombre del archivo.
        
        Returns:
            str: Ruta del archivo generado.
        """
        clientes_filtrados = [c for c in lista_clientes if isinstance(c, tipo_clase)]
        
        if not nombre_archivo:
            tipo_nombre = tipo_clase.__name__.replace('Cliente', '').lower()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"clientes_{tipo_nombre}_{timestamp}.csv"
        
        return cls.exportar_clientes(clientes_filtrados, nombre_archivo)
