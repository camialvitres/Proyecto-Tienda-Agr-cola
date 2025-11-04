"""
Clase Producto - Clase base para todos los productos
"""

from abc import ABC, abstractmethod

class Producto(ABC):
    """
    Clase abstracta base para todos los productos de la tienda.
    Define la estructura común que deben tener todos los productos.
    
    Atributos:
        nombre (str): Nombre del producto
        precio (float): Precio del producto
    """
    
    def __init__(self, nombre: str, precio: float):
        """
        Constructor de la clase Producto
        
        Args:
            nombre (str): Nombre del producto
            precio (float): Precio del producto
        
        Raises:
            ValueError: Si algún parámetro no es válido
        """
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del producto es obligatorio")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        
        self._nombre = nombre.strip()
        self._precio = float(precio)
    
    @property
    def nombre(self) -> str:
        """Obtiene el nombre del producto"""
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor: str):
        """Establece el nombre del producto"""
        if not valor or not valor.strip():
            raise ValueError("El nombre del producto es obligatorio")
        self._nombre = valor.strip()
    
    @property
    def precio(self) -> float:
        """Obtiene el precio del producto"""
        return self._precio
    
    @precio.setter
    def precio(self, valor: float):
        """Establece el precio del producto"""
        if valor <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        self._precio = float(valor)
    
    @abstractmethod
    def obtener_informacion(self) -> str:
        """
        Método abstracto que debe implementar cada producto
        para retornar su información específica
        """
        pass
    
    def __str__(self) -> str:
        """Representación en string del producto"""
        return f"{self._nombre} - ${self._precio:,.2f}"
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return f"Producto(nombre='{self._nombre}', precio={self._precio})"