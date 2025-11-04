"""
Clase ProductoControl - Clase base para productos de control (Fertilizantes y Control de Plagas)
"""

from .producto import Producto

class ProductoControl(Producto):
    """
    Clase que representa un producto de control.
    Hereda de Producto y es la clase padre de Fertilizante y ControlPlagas.
    
    Atributos:
        nombre (str): Nombre del producto
        precio (float): Precio del producto
        registro_ica (str): Registro ICA del producto
        frecuencia_aplicacion (int): Frecuencia de aplicación en días
    """
    
    def __init__(self, nombre: str, precio: float, registro_ica: str, frecuencia_aplicacion: int):
        """
        Constructor de la clase ProductoControl
        
        Args:
            nombre (str): Nombre del producto
            precio (float): Precio del producto
            registro_ica (str): Registro ICA del producto
            frecuencia_aplicacion (int): Frecuencia de aplicación en días
        
        Raises:
            ValueError: Si algún parámetro no es válido
        """
        super().__init__(nombre, precio)
        
        if not registro_ica or not registro_ica.strip():
            raise ValueError("El registro ICA es obligatorio")
        if frecuencia_aplicacion <= 0:
            raise ValueError("La frecuencia de aplicación debe ser mayor a 0 días")
        
        self._registro_ica = registro_ica.strip()
        self._frecuencia_aplicacion = int(frecuencia_aplicacion)
    
    @property
    def registro_ica(self) -> str:
        """Obtiene el registro ICA del producto"""
        return self._registro_ica
    
    @registro_ica.setter
    def registro_ica(self, valor: str):
        """Establece el registro ICA del producto"""
        if not valor or not valor.strip():
            raise ValueError("El registro ICA es obligatorio")
        self._registro_ica = valor.strip()
    
    @property
    def frecuencia_aplicacion(self) -> int:
        """Obtiene la frecuencia de aplicación en días"""
        return self._frecuencia_aplicacion
    
    @frecuencia_aplicacion.setter
    def frecuencia_aplicacion(self, valor: int):
        """Establece la frecuencia de aplicación"""
        if valor <= 0:
            raise ValueError("La frecuencia de aplicación debe ser mayor a 0 días")
        self._frecuencia_aplicacion = int(valor)
    
    def obtener_informacion(self) -> str:
        """
        Retorna la información básica del producto de control
        
        Returns:
            str: Información del producto
        """
        return (f"Producto de Control: {self.nombre}\n"
                f"Registro ICA: {self._registro_ica}\n"
                f"Frecuencia: Cada {self._frecuencia_aplicacion} días\n"
                f"Precio: ${self.precio:,.2f}")
    
    def __str__(self) -> str:
        """Representación en string del producto de control"""
        return f"{self.nombre} (ICA: {self._registro_ica}) - Cada {self._frecuencia_aplicacion} días - ${self.precio:,.2f}"
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return (f"ProductoControl(nombre='{self.nombre}', precio={self.precio}, "
                f"registro_ica='{self._registro_ica}', frecuencia={self._frecuencia_aplicacion})")