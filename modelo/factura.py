"""
Clase Factura - Representa una factura o pedido de la tienda
"""

from datetime import datetime
from typing import List

class Factura:
    """
    Clase que representa una factura o pedido.
    Una factura contiene múltiples productos (relación de composición).
    
    Atributos:
        numero_factura (str): Número único de la factura
        fecha (datetime): Fecha en que se realizó la factura
        productos (list): Lista de tuplas (producto, cantidad)
    """
    
    def __init__(self, numero_factura: str, fecha: datetime = None):
        """
        Constructor de la clase Factura
        
        Args:
            numero_factura (str): Número único de la factura
            fecha (datetime, optional): Fecha de la factura. Si no se proporciona, usa la fecha actual
        
        Raises:
            ValueError: Si algún parámetro no es válido
        """
        if not numero_factura or not numero_factura.strip():
            raise ValueError("El número de factura es obligatorio")
        
        self._numero_factura = numero_factura.strip()
        self._fecha = fecha if fecha else datetime.now()
        self._productos = []  # Lista de tuplas (producto, cantidad)
        
        if self._fecha > datetime.now():
            raise ValueError("La fecha de la factura no puede ser futura")
    
    @property
    def numero_factura(self) -> str:
        """Obtiene el número de factura"""
        return self._numero_factura
    
    @property
    def fecha(self) -> datetime:
        """Obtiene la fecha de la factura"""
        return self._fecha
    
    @property
    def productos(self) -> List[tuple]:
        """Obtiene la lista de productos (copia)"""
        return self._productos.copy()
    
    def agregar_producto(self, producto, cantidad: int = 1):
        """
        Agrega un producto a la factura
        
        Args:
            producto: Instancia del producto a agregar
            cantidad (int): Cantidad del producto (por defecto 1)
        
        Raises:
            ValueError: Si la cantidad no es válida
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        # Verificar si el producto ya existe en la factura
        for i, (prod, cant) in enumerate(self._productos):
            if prod == producto:
                # Si existe, actualizar la cantidad
                self._productos[i] = (prod, cant + cantidad)
                return
        
        # Si no existe, agregarlo
        self._productos.append((producto, cantidad))
    
    def eliminar_producto(self, producto):
        """
        Elimina un producto de la factura
        
        Args:
            producto: Instancia del producto a eliminar
        """
        self._productos = [(p, c) for p, c in self._productos if p != producto]
    
    def obtener_cantidad_productos(self) -> int:
        """
        Obtiene el número total de productos en la factura
        
        Returns:
            int: Cantidad total de productos
        """
        return sum(cantidad for _, cantidad in self._productos)
    
    @property
    def valor_total(self) -> float:
        """
        Calcula el valor total de la factura
        
        Returns:
            float: Valor total de todos los productos
        """
        return sum(producto.precio * cantidad for producto, cantidad in self._productos)
    
    def obtener_detalle(self) -> str:
        """
        Obtiene el detalle completo de la factura
        
        Returns:
            str: Detalle formateado de la factura
        """
        detalle = f"\n{'='*60}\n"
        detalle += f"FACTURA No. {self._numero_factura}\n"
        detalle += f"Fecha: {self._fecha.strftime('%d/%m/%Y %H:%M:%S')}\n"
        detalle += f"{'='*60}\n\n"
        
        if not self._productos:
            detalle += "No hay productos en esta factura\n"
        else:
            detalle += f"{'PRODUCTO':<30} {'CANT':<6} {'PRECIO':>10} {'SUBTOTAL':>12}\n"
            detalle += f"{'-'*60}\n"
            
            for producto, cantidad in self._productos:
                subtotal = producto.precio * cantidad
                detalle += f"{producto.nombre[:28]:<30} {cantidad:<6} ${producto.precio:>9,.2f} ${subtotal:>11,.2f}\n"
            
            detalle += f"{'-'*60}\n"
            detalle += f"{'TOTAL:':<48} ${self.valor_total:>11,.2f}\n"
        
        detalle += f"{'='*60}\n"
        return detalle
    
    def __str__(self) -> str:
        """Representación en string de la factura"""
        return (f"Factura {self._numero_factura} - {self._fecha.strftime('%d/%m/%Y')} - "
                f"{len(self._productos)} producto(s) - Total: ${self.valor_total:,.2f}")
    
    def __repr__(self) -> str:
        """Representación para debugging"""
        return (f"Factura(numero='{self._numero_factura}', fecha='{self._fecha}', "
                f"productos={len(self._productos)}, total={self.valor_total})")