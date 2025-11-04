"""
Clase Antibiotico - Representa un antibiótico para animales de granja
"""

from .producto import Producto
from enum import Enum

class TipoAnimal(Enum):
    """Enumeración de tipos de animales"""
    BOVINOS = "Bovinos"
    CAPRINOS = "Caprinos"
    PORCINOS = "Porcinos"

class Antibiotico(Producto):
    """
    Clase que representa un antibiótico para animales de granja.
    Hereda directamente de Producto.
    
    Atributos:
        nombre (str): Nombre del antibiótico
        precio (float): Precio del antibiótico
        dosis (float): Dosis en Kg (entre 400 y 600)
        tipo_animal (TipoAnimal): Tipo de animal al que se aplica
    """
    
    def __init__(self, nombre: str, precio: float, dosis: float, tipo_animal: TipoAnimal):
        """
        Constructor de la clase Antibiotico
        
        Args:
            nombre (str): Nombre del antibiótico
            precio (float): Precio del antibiótico
            dosis (float): Dosis en Kg (debe estar entre 400 y 600)
            tipo_animal (TipoAnimal): Tipo de animal (Bovinos, Caprinos o Porcinos)
        
        Raises:
            ValueError: Si algún parámetro no es válido
        """
        super().__init__(nombre, precio)
        
        if not isinstance(tipo_animal, TipoAnimal):
            raise ValueError("El tipo de animal debe ser una instancia de TipoAnimal")
        if not (400 <= dosis <= 600):
            raise ValueError("La dosis debe estar entre 400Kg y 600Kg")
        
        self._dosis = float(dosis)
        self._tipo_animal = tipo_animal
    
    @property
    def dosis(self) -> float:
        """Obtiene la dosis del antibiótico"""
        return self._dosis
    
    @dosis.setter
    def dosis(self, valor: float):
        """Establece la dosis del antibiótico"""
        if not (400 <= valor <= 600):
            raise ValueError("La dosis debe estar entre 400Kg y 600Kg")
        self._dosis = float(valor)
    
    @property
    def tipo_animal(self) -> TipoAnimal:
        """Obtiene el tipo de animal"""
        return self._tipo_animal
    
    @tipo_animal.setter
    def tipo_animal(self, valor: TipoAnimal):
        """Establece el tipo de animal"""
        if not isinstance(valor, TipoAnimal):
            raise ValueError("El tipo de animal debe ser una instancia de TipoAnimal")
        self._tipo_animal = valor
    
    def es_compatible_con_animal(self, tipo: TipoAnimal) -> bool:
        """
        Verifica si el antibiótico es compatible con un tipo de animal
        
        Args:
            tipo (TipoAnimal): Tipo de animal a verificar
        
        Returns:
            bool: True si es compatible, False en caso contrario
        """
        return self._tipo_animal == tipo
    
    def obtener_informacion(self) -> str:
        """
        Retorna la información completa del antibiótico
        
        Returns:
            str: Información del antibiótico
        """
        return (f"ANTIBIÓTICO: {self.nombre}\n"
                f"Dosis: {self._dosis}Kg\n"
                f"Tipo de animal: {self._tipo_animal.value}\n"
                f"Precio: ${self.precio:,.2f}")
    
    def __str__(self) -> str:
        """Representación en string del antibiótico"""
        return (f"Antibiótico: {self.nombre} - "
                f"{self._tipo_animal.value} - {self._dosis}Kg - ${self.precio:,.2f}")
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return (f"Antibiotico(nombre='{self.nombre}', precio={self.precio}, "
                f"dosis={self._dosis}, tipo_animal={self._tipo_animal})")