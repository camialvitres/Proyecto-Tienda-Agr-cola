"""
Clase Fertilizante - Representa un producto de control tipo fertilizante
"""

from datetime import datetime
from .producto_control import ProductoControl

class Fertilizante(ProductoControl):
    """
    Clase que representa un fertilizante.
    Hereda de ProductoControl.
    
    Atributos adicionales:
        fecha_ultima_aplicacion (datetime): Fecha de la última aplicación del fertilizante
    """
    
    def __init__(self, nombre: str, precio: float, registro_ica: str, 
                 frecuencia_aplicacion: int, fecha_ultima_aplicacion: datetime):
        """
        Constructor de la clase Fertilizante
        
        Args:
            nombre (str): Nombre del fertilizante
            precio (float): Precio del fertilizante
            registro_ica (str): Registro ICA del producto
            frecuencia_aplicacion (int): Frecuencia de aplicación en días
            fecha_ultima_aplicacion (datetime): Fecha de la última aplicación
        
        Raises:
            ValueError: Si algún parámetro no es válido
        """
        super().__init__(nombre, precio, registro_ica, frecuencia_aplicacion)
        
        if not isinstance(fecha_ultima_aplicacion, datetime):
            raise ValueError("La fecha de última aplicación debe ser un objeto datetime")
        if fecha_ultima_aplicacion > datetime.now():
            raise ValueError("La fecha de última aplicación no puede ser futura")
        
        self._fecha_ultima_aplicacion = fecha_ultima_aplicacion
    
    @property
    def fecha_ultima_aplicacion(self) -> datetime:
        """Obtiene la fecha de última aplicación"""
        return self._fecha_ultima_aplicacion
    
    @fecha_ultima_aplicacion.setter
    def fecha_ultima_aplicacion(self, valor: datetime):
        """Establece la fecha de última aplicación"""
        if not isinstance(valor, datetime):
            raise ValueError("La fecha de última aplicación debe ser un objeto datetime")
        if valor > datetime.now():
            raise ValueError("La fecha de última aplicación no puede ser futura")
        self._fecha_ultima_aplicacion = valor
    
    def dias_desde_ultima_aplicacion(self) -> int:
        """
        Calcula los días transcurridos desde la última aplicación
        
        Returns:
            int: Número de días desde la última aplicación
        """
        delta = datetime.now() - self._fecha_ultima_aplicacion
        return delta.days
    
    def requiere_nueva_aplicacion(self) -> bool:
        """
        Determina si el fertilizante requiere una nueva aplicación
        
        Returns:
            bool: True si requiere aplicación, False en caso contrario
        """
        return self.dias_desde_ultima_aplicacion() >= self.frecuencia_aplicacion
    
    def obtener_informacion(self) -> str:
        """
        Retorna la información completa del fertilizante
        
        Returns:
            str: Información del fertilizante
        """
        fecha_str = self._fecha_ultima_aplicacion.strftime("%d/%m/%Y")
        dias = self.dias_desde_ultima_aplicacion()
        requiere = "SÍ" if self.requiere_nueva_aplicacion() else "NO"
        
        return (f"FERTILIZANTE: {self.nombre}\n"
                f"Registro ICA: {self.registro_ica}\n"
                f"Frecuencia de aplicación: Cada {self.frecuencia_aplicacion} días\n"
                f"Última aplicación: {fecha_str} (hace {dias} días)\n"
                f"Requiere nueva aplicación: {requiere}\n"
                f"Precio: ${self.precio:,.2f}")
    
    def __str__(self) -> str:
        """Representación en string del fertilizante"""
        fecha_str = self._fecha_ultima_aplicacion.strftime("%d/%m/%Y")
        return f"Fertilizante: {self.nombre} - Última aplicación: {fecha_str} - ${self.precio:,.2f}"
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return (f"Fertilizante(nombre='{self.nombre}', precio={self.precio}, "
                f"registro_ica='{self.registro_ica}', frecuencia={self.frecuencia_aplicacion}, "
                f"fecha_ultima_aplicacion='{self._fecha_ultima_aplicacion}')")