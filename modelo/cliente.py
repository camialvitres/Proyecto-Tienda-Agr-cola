"""
Clase Cliente - Representa un cliente de la tienda agrícola
"""

class Cliente:
    """
    Clase que representa a un cliente de la tienda.
    Un cliente puede tener múltiples facturas asociadas (relación de composición).
    
    Atributos:
        nombre (str): Nombre del cliente
        cedula (str): Cédula del cliente
        facturas (list): Lista de facturas asociadas al cliente
    """
    
    def __init__(self, nombre: str, cedula: str):
        """
        Constructor de la clase Cliente
        
        Args:
            nombre (str): Nombre del cliente
            cedula (str): Cédula del cliente
        
        Raises:
            ValueError: Si algún parámetro está vacío
        """
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del cliente es obligatorio")
        if not cedula or not cedula.strip():
            raise ValueError("La cédula del cliente es obligatoria")
        
        self._nombre = nombre.strip()
        self._cedula = cedula.strip()
        self._facturas = []
    
    @property
    def nombre(self) -> str:
        """Obtiene el nombre del cliente"""
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor: str):
        """Establece el nombre del cliente"""
        if not valor or not valor.strip():
            raise ValueError("El nombre del cliente es obligatorio")
        self._nombre = valor.strip()
    
    @property
    def cedula(self) -> str:
        """Obtiene la cédula del cliente"""
        return self._cedula
    
    @cedula.setter
    def cedula(self, valor: str):
        """Establece la cédula del cliente"""
        if not valor or not valor.strip():
            raise ValueError("La cédula del cliente es obligatoria")
        self._cedula = valor.strip()
    
    @property
    def facturas(self) -> list:
        """Obtiene la lista de facturas del cliente"""
        return self._facturas.copy()
    
    def agregar_factura(self, factura):
        """
        Agrega una factura al historial del cliente
        
        Args:
            factura: Instancia de Factura a agregar
        """
        if factura not in self._facturas:
            self._facturas.append(factura)
    
    def obtener_total_compras(self) -> float:
        """
        Calcula el total de todas las compras del cliente
        
        Returns:
            float: Suma total de todas las facturas
        """
        return sum(factura.valor_total for factura in self._facturas)
    
    def obtener_cantidad_facturas(self) -> int:
        """
        Obtiene la cantidad de facturas del cliente
        
        Returns:
            int: Número de facturas
        """
        return len(self._facturas)
    
    def __str__(self) -> str:
        """Representación en string del cliente"""
        return f"Cliente: {self._nombre} (CC: {self._cedula}) - {len(self._facturas)} factura(s)"
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return f"Cliente(nombre='{self._nombre}', cedula='{self._cedula}', facturas={len(self._facturas)})"
        