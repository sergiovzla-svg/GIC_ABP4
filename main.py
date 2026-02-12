"""
Módulo principal del sistema GIC (Gestión de Clientes).
Maneja la interfaz de consola, flujo de usuario y excepciones de SolutionTech.
"""

import os
from modelos.cliente import Direccion
from modelos.tipos_clientes import ClienteRegular, ClientePremium, ClienteCorporativo
from servicios.validador import Validador
from servicios.gestor_datos import GestorDatos
from servicios.exportador_csv import ExportadorCSV
from excepciones.errores import (
    ValidationError,
    ClienteNoEncontradoError,
    DatosPersistenciaError,
    CancelacionProcesoError
)

def limpiar_pantalla():
    """Limpia la terminal según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def input_cancelable(mensaje):
    """Solicita entrada al usuario permitiendo cancelar con 'X'."""
    valor = input(mensaje)
    if valor.strip().upper() in ["CANCELAR", "X"]:
        raise CancelacionProcesoError("Operación cancelada por el usuario.")
    return valor

def buscar_cliente_por_id(clientes):
    """Busca un cliente por ID y maneja errores de formato."""
    try:
        valor = input_cancelable("\nIngrese ID del cliente: ")
        id_busc = int(valor)
        for c in clientes:
            if c.id_cliente == id_busc:
                return c
        raise ClienteNoEncontradoError(id_busc)
    except CancelacionProcesoError as exc:
        # Imprimimos aviso para evitar el error de 'raise immediately'
        print("\n↩️ Volviendo al menú...")
        raise exc
    except ValueError as exc:
        raise ValidationError("ID debe ser un número válido", "id_cliente") from exc

def menu():
    """Muestra el menú principal y retorna la opción seleccionada."""
    print("\n" + "="*53)
    print("   SISTEMA GIC - GESTIÓN DE CLIENTES SOLUTIONTECH   ")
    print("="*53)
    print("1. Agregar Nuevo Cliente")
    print("2. Listar Todos los Clientes")
    print("3. Editar Cliente (Modificar)")
    print("4. Eliminar Cliente")
    print("5. Buscar Clientes")
    print("6. Exportar a CSV")
    print("7. Guardar y Salir")
    print("="*53)
    return input("Seleccione una opción: ")

def solicitar_datos_basicos():
    """Captura y valida nombre, email, teléfono y dirección."""
    print("\n(Escriba 'X' para cancelar)")
    while True:
        try:
            nombre = input_cancelable("Nombre: ")
            nombre = Validador.validar_nombre(nombre)
            break
        except ValidationError as e:
            print(f"❌ {e}")
    while True:
        try:
            email = input_cancelable("Email: ")
            email = Validador.validar_email(email)
            break
        except ValidationError as e:
            print(f"❌ {e}")
    while True:
        try:
            tel = input_cancelable("Teléfono: ")
            tel = Validador.validar_telefono(tel)
            break
        except ValidationError as e:
            print(f"❌ {e}")
    print("\n--- Dirección ---")
    calle = input_cancelable("Calle: ")
    comuna = input_cancelable("Comuna: ")
    ciudad = input_cancelable("Ciudad: ")
    pais = input_cancelable("País: ")
    return nombre, email, tel, Direccion(calle, comuna, ciudad, pais)

def buscar_clientes_avanzado(clientes):
    """Interfaz para filtros de búsqueda avanzada."""
    limpiar_pantalla()
    print("--- BÚSQUEDA AVANZADA ---")
    print("1. Por Nombre | 2. Por Email | 3. Por Tipo | 4. Por Ciudad | 5. Volver")
    op = input("\nSeleccione: ")
    if op.upper() == 'X' or op == "5":
        return
    res = []
    try:
        if op == "1":
            term = input_cancelable("Nombre: ").lower()
            res = [c for c in clientes if term in c.nombre.lower()]
        elif op == "2":
            term = input_cancelable("Email: ").lower()
            res = [c for c in clientes if term in c.email.lower()]
        elif op == "3":
            print("1.Regular | 2.Premium | 3.Corp")
            t_op = input_cancelable("Tipo: ")
            t_map = {"1": ClienteRegular, "2": ClientePremium, "3": ClienteCorporativo}
            if t_op in t_map:
                res = [c for c in clientes if isinstance(c, t_map[t_op])]
        elif op == "4":
            ciu = input_cancelable("Ciudad: ").lower()
            res = [c for c in clientes if ciu in c.direccion.ciudad.lower()]
        if res:
            print(f"\n✅ Hallados {len(res)} cliente(s):")
            for c in res:
                print(f"[{c.id_cliente}] {c.nombre} ({c.email})")
        else:
            print("\n❌ Sin resultados.")
    except CancelacionProcesoError as e:
        print(f"\n↩️ {e}")
    input("\nPresione Enter para continuar...")

def editar_cliente_con_validacion(cliente):
    """Modifica campos de un cliente con validación inmediata."""
    if not cliente:
        return
    print(f"Editando a: {cliente.nombre}")
    print("1.Nombre | 2.Email | 3.Teléfono | 4.Dirección")
    op = input("Opción (X para cancelar): ")
    try:
        if op == "1":
            cliente.nombre = Validador.validar_nombre(input_cancelable("Nombre: "))
        elif op == "2":
            cliente.email = Validador.validar_email(input_cancelable("Email: "))
        elif op == "3":
            cliente.telefono = Validador.validar_telefono(input_cancelable("Tel: "))
        elif op == "4":
            cliente.direccion.calle_num = input_cancelable("Calle: ")
            cliente.direccion.comuna = input_cancelable("Comuna: ")
            cliente.direccion.ciudad = input_cancelable("Ciudad: ")
        print("✅ Cliente actualizado.")
    except (ValidationError, CancelacionProcesoError) as e:
        print(f"\n❌ {e}")

def main():
    """Bucle principal de la aplicación."""
    try:
        clientes = GestorDatos.cargar_clientes()
    except DatosPersistenciaError:
        print("⚠️ Iniciando con lista vacía.")
        clientes = []

    while True:
        opcion = menu()
        try:
            if opcion == "1":
                limpiar_pantalla()
                t = input("Tipo (1.Reg|2.Pre|3.Corp): ")
                nid = (clientes[-1].id_cliente + 1) if clientes else 1
                nom, em, tel, di = solicitar_datos_basicos()
                nuevo = None
                if t == "1":
                    nuevo = ClienteRegular(nid, nom, em, tel, di)
                elif t == "2":
                    pts = Validador.validar_puntos(input_cancelable("Puntos: "))
                    nuevo = ClientePremium(nid, nom, em, tel, di, pts)
                elif t == "3":
                    ej = input_cancelable("Ejecutivo: ")
                    nuevo = ClienteCorporativo(nid, nom, em, tel, di, ej)
                if nuevo:
                    clientes.append(nuevo)
                    print("✅ Cliente agregado.")
            elif opcion == "2":
                limpiar_pantalla()
                for c in clientes:
                    print(f"[{c.id_cliente}] {c.nombre} - {c.direccion.ciudad}")
                input("\nEnter para continuar...")
            elif opcion == "3":
                c_edit = buscar_cliente_por_id(clientes)
                editar_cliente_con_validacion(c_edit)
            elif opcion == "4":
                c_del = buscar_cliente_por_id(clientes)
                if input(f"¿Borrar a {c_del.nombre}? (s/n): ").lower() == 's':
                    clientes.remove(c_del)
                    print("🗑️ Borrado.")
            elif opcion == "5":
                buscar_clientes_avanzado(clientes)
            elif opcion == "6":
                ExportadorCSV.exportar_clientes(clientes)
                print("✅ Exportado.")
            elif opcion == "7":
                GestorDatos.guardar_clientes(clientes)
                print("💾 Datos guardados. ¡Adiós!")
                break
        except (ValidationError, ClienteNoEncontradoError, CancelacionProcesoError) as e:
            print(f"\n⚠️ {e}")
        except DatosPersistenciaError as e:
            print(f"\n❌ Error de guardado: {e}")

if __name__ == "__main__":
    main()
