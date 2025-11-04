"""
Clase ControlPlagas - Representa un producto de control tipo control de plagas
"""

from .producto_control import ProductoControl

class ControlPlagas(ProductoControl):
    """
    Clase que representa un producto de control de plagas.
    Hereda de ProductoControl.
    
    Atributos adicionales:
        periodo_carencia (int): Tiempo en días que debe transcurrir entre la última 
                               aplicación y la cosecha
    """
    
    def __init__(self, nombre: str, precio: float, registro_ica: str, 
                 frecuencia_aplicacion: int, periodo_carencia: int):
        """
        Constructor de la clase ControlPlagas
        
        Args:
            nombre (str): Nombre del producto
            precio (float): Precio del producto
            registro_ica (str): Registro ICA del producto
            frecuencia_aplicacion (int): Frecuencia de aplicación en días
            periodo_carencia (int): Periodo de carencia en días
        
        Raises:
            ValueError: Si algún parámetro no es válido
        """
        super().__init__(nombre, precio, registro_ica, frecuencia_aplicacion)
        
        if periodo_carencia < 0:
            raise ValueError("El periodo de carencia no puede ser negativo")
        
        self._periodo_carencia = int(periodo_carencia)
    
    @property
    def periodo_carencia(self) -> int:
        """Obtiene el periodo de carencia en días"""
        return self._periodo_carencia
    
    @periodo_carencia.setter
    def periodo_carencia(self, valor: int):
        """Establece el periodo de carencia"""
        if valor < 0:
            raise ValueError("El periodo de carencia no puede ser negativo")
        self._periodo_carencia = int(valor)
    
    def es_seguro_para_cosecha(self, dias_desde_aplicacion: int) -> bool:
        """
        Determina si es seguro cosechar después de ciertos días de la aplicación
        
        Args:
            dias_desde_aplicacion (int): Días transcurridos desde la aplicación
        
        Returns:
            bool: True si es seguro cosechar, False en caso contrario
        """
        return dias_desde_aplicacion >= self._periodo_carencia
    
    def obtener_informacion(self) -> str:
        """
        Retorna la información completa del control de plagas
        
        Returns:
            str: Información del producto
        """
        return (f"CONTROL DE PLAGAS: {self.nombre}\n"
                f"Registro ICA: {self.registro_ica}\n"
                f"Frecuencia de aplicación: Cada {self.frecuencia_aplicacion} días\n"
                f"Periodo de carencia: {self._periodo_carencia} días\n"
                f"Precio: ${self.precio:,.2f}")
    
    def __str__(self) -> str:
        """Representación en string del control de plagas"""
        return (f"Control de Plagas: {self.nombre} - "
                f"Carencia: {self._periodo_carencia} días - ${self.precio:,.2f}")
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return (f"ControlPlagas(nombre='{self.nombre}', precio={self.precio}, "
                f"registro_ica='{self.registro_ica}', frecuencia={self.frecuencia_aplicacion}, "
                f"periodo_carencia={self._periodo_carencia})")