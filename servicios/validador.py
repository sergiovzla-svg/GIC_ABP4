import re
from excepciones.errores import ValidationError

class Validador:
    """
    Clase de servicio para centralizar todas las reglas de negocio
    y validaciones del sistema (Manual M4 AE2).
    
    Lanza excepciones ValidationError cuando los datos no son válidos.
    """

    @staticmethod
    def validar_nombre(nombre):
        """Valida que el nombre no esté vacío y tenga un largo mínimo."""
        nombre = nombre.strip()
        if len(nombre) < 3:
            raise ValidationError("El nombre debe tener al menos 3 caracteres.", "nombre")
        return nombre

    @staticmethod
    def validar_email(email):
        """
        Valida el formato de email usando expresiones regulares.
        Asegura que contenga un usuario, el símbolo @ y un dominio.
        """
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron, email):
            raise ValidationError("Formato de email inválido (ejemplo: usuario@dominio.com).", "email")
        return email

    @staticmethod
    def validar_telefono(telefono):
        """
        Valida formato internacional (E.164 simplificado).
        Debe comenzar con '+' seguido de 9 a 15 dígitos.
        Ejemplo: +56912345678
        """
        # Explicación del patrón:
        # ^\+    : Debe iniciar con el símbolo más.
        # \d{9,15} : Seguido de entre 9 y 15 dígitos numéricos.
        # $      : Fin de la cadena.
        patron = r"^\+\d{9,15}$"
        
        if not re.match(patron, telefono):
            raise ValidationError(
                "Formato inválido. Debe iniciar con '+' y el código de país (ej: +56912345678).",
                "telefono"
            )
        return telefono
    
    @staticmethod
    def validar_direccion(direccion):
        """Valida que la dirección tenga un formato mínimo aceptable."""
        direccion = direccion.strip()
        if len(direccion) < 5:
            raise ValidationError("La dirección es demasiado corta (mínimo 5 caracteres).", "direccion")
        return direccion

    @staticmethod
    def validar_puntos(puntos):
        """Valida que los puntos para clientes Premium sean un entero positivo."""
        try:
            val = int(puntos)
            if val < 0:
                raise ValidationError("Los puntos no pueden ser negativos.", "puntos")
            return val
        except ValueError:
            raise ValidationError("Los puntos deben ser un número entero.", "puntos")