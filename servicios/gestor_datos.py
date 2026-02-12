import json
import os
from modelos.cliente import Direccion
from modelos.tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo
from excepciones.errores import DatosPersistenciaError

class GestorDatos:
    """
    Servicio de Persistencia (Manual M4 AE6).
    
    Maneja la conversión entre objetos de Python y el archivo JSON,
    asegurando que los datos se mantengan guardados al cerrar el programa.
    """

    ARCHIVO = "datos_clientes.json"

    @classmethod
    def guardar_clientes(cls, lista_clientes):
        """
        Convierte la lista de objetos Cliente a formato JSON.
        
        Args:
            lista_clientes (list): Lista que contiene objetos de tipo Cliente.
        """
        datos_preparados = []

        for c in lista_clientes:
            dict_cliente = {
                "id": c.id_cliente,
                "nombre": c.nombre,
                "email": c.email,
                "telefono": c.telefono,
                "tipo": c.__class__.__name__,
                "direccion": {
                    "calle_num": c.direccion.calle_num,
                    "comuna": c.direccion.comuna,
                    "ciudad": c.direccion.ciudad,
                    "pais": c.direccion.pais,
                },
            }

            if isinstance(c, ClientePremium):
                dict_cliente["puntos"] = c.puntos
            elif isinstance(c, ClienteCorporativo):
                dict_cliente["ejecutivo"] = c.ejecutivo

            datos_preparados.append(dict_cliente)

        try:
            with open(cls.ARCHIVO, "w", encoding="utf-8") as f:
                json.dump(datos_preparados, f, indent=4, ensure_ascii=False)
        except IOError as e:
            raise DatosPersistenciaError(f"Error al guardar los datos: {e}")

    @classmethod
    def cargar_clientes(cls):
        """
        Lee el archivo JSON y reconstruye los objetos Cliente y Direccion.
        
        Returns:
            list: Una lista de objetos (Regular, Premium o Corporativo).
        """
        if not os.path.exists(cls.ARCHIVO):
            return []

        try:
            with open(cls.ARCHIVO, "r", encoding="utf-8") as f:
                datos = json.load(f)
                clientes_objetos = []

                for d in datos:
                    # 1. Reconstruimos el objeto Direccion
                    dir_data = d["direccion"]
                    obj_dir = Direccion(
                        dir_data["calle_num"],
                        dir_data["comuna"],
                        dir_data["ciudad"],
                        dir_data["pais"],
                    )

                    # 2. Inicializamos obj para evitar el error de "posiblemente sin asignar"
                    obj = None
                    tipo = d["tipo"]

                    # 3. Reconstrucción con el orden correcto de argumentos
                    if tipo == "ClienteRegular":
                        obj = ClienteRegular(
                            d["id"], d["nombre"], d["email"], d["telefono"], obj_dir
                        )
                    elif tipo == "ClientePremium":
                        obj = ClientePremium(
                            d["id"], d["nombre"], d["email"], d["telefono"], 
                            obj_dir, d.get("puntos", 0)
                        )
                    elif tipo == "ClienteCorporativo":
                        obj = ClienteCorporativo(
                            d["id"], d["nombre"], d["email"], d["telefono"], 
                            obj_dir, d.get("ejecutivo", "Sin asignar")
                        )

                    # 4. Solo agregamos si el objeto fue creado exitosamente
                    if obj:
                        clientes_objetos.append(obj)

                return clientes_objetos
        except json.JSONDecodeError as e:
            raise DatosPersistenciaError(f"Error al leer el archivo JSON: {e}")
        except KeyError as e:
            raise DatosPersistenciaError(f"Estructura de datos incorrecta: {e}")
        except IOError as e:
            raise DatosPersistenciaError(f"Error al leer el archivo: {e}")
