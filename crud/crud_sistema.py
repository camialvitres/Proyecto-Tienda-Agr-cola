from datetime import datetime
from typing import List, Optional, Dict
from modelo import Cliente, Factura, Fertilizante, ControlPlagas, Antibiotico, TipoAnimal


class CRUDSistema:
    
    def __init__(self):
        self._clientes: Dict[str, Cliente] = {}
        self._facturas: Dict[str, Factura] = {}
        self._productos: List = []
    
    # ==================== CLIENTES ====================
    
    def crear_cliente(self, nombre: str, cedula: str) -> Cliente:
        if cedula in self._clientes:
            raise ValueError(f"Ya existe un cliente con cédula {cedula}")
        
        cliente = Cliente(nombre, cedula)
        self._clientes[cedula] = cliente
        return cliente
    
    def obtener_cliente(self, cedula: str) -> Optional[Cliente]:
        return self._clientes.get(cedula)
    
    def buscar_por_cedula(self, cedula: str) -> Optional[Dict]:
        cliente = self._clientes.get(cedula)
        
        if not cliente:
            return None
        
        resultado = {
            'cliente': cliente,
            'facturas': cliente.facturas,
            'total_facturas': cliente.obtener_cantidad_facturas(),
            'total_gastado': cliente.obtener_total_compras(),
            'productos_comprados': []
        }
        
        for factura in cliente.facturas:
            for producto, cantidad in factura.productos:
                resultado['productos_comprados'].append({
                    'producto': producto,
                    'cantidad': cantidad,
                    'factura': factura.numero_factura
                })
        
        return resultado
    
    def listar_clientes(self) -> List[Cliente]:
        return list(self._clientes.values())
    
    def actualizar_cliente(self, cedula: str, nuevo_nombre: str = None) -> bool:
        cliente = self._clientes.get(cedula)
        if not cliente:
            return False
        
        if nuevo_nombre:
            cliente.nombre = nuevo_nombre
        
        return True
    
    def eliminar_cliente(self, cedula: str) -> bool:
        if cedula in self._clientes:
            del self._clientes[cedula]
            return True
        return False
    
    # ==================== FACTURAS ====================
    
    def crear_factura(self, numero_factura: str, cedula_cliente: str, fecha: datetime = None) -> Factura:
        if numero_factura in self._facturas:
            raise ValueError(f"Ya existe una factura con número {numero_factura}")
        
        cliente = self._clientes.get(cedula_cliente)
        if not cliente:
            raise ValueError(f"No existe un cliente con cédula {cedula_cliente}")
        
        factura = Factura(numero_factura, fecha)
        self._facturas[numero_factura] = factura
        cliente.agregar_factura(factura)
        
        return factura
    
    def obtener_factura(self, numero_factura: str) -> Optional[Factura]:
        return self._facturas.get(numero_factura)
    
    def listar_facturas(self) -> List[Factura]:
        return list(self._facturas.values())
    
    def eliminar_factura(self, numero_factura: str) -> bool:
        if numero_factura in self._facturas:
            del self._facturas[numero_factura]
            return True
        return False
    
    # ==================== PRODUCTOS ====================
    
    def agregar_producto_inventario(self, producto) -> None:
        self._productos.append(producto)
    
    def listar_productos(self) -> List:
        return self._productos.copy()
    
    def buscar_producto_por_nombre(self, nombre: str) -> Optional:
        for producto in self._productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None
    
    def agregar_producto_a_factura(self, numero_factura: str, producto, cantidad: int) -> bool:
        factura = self._facturas.get(numero_factura)
        if not factura:
            return False
        
        factura.agregar_producto(producto, cantidad)
        return True
    
    # ==================== REPORTES ====================
    
    def obtener_reporte_completo(self) -> Dict:
        total_clientes = len(self._clientes)
        total_facturas = len(self._facturas)
        total_productos = len(self._productos)
        
        ventas_totales = sum(factura.valor_total for factura in self._facturas.values())
        
        return {
            'total_clientes': total_clientes,
            'total_facturas': total_facturas,
            'total_productos': total_productos,
            'ventas_totales': ventas_totales,
            'clientes': list(self._clientes.values()),
            'facturas': list(self._facturas.values())
        }
    
    def obtener_clientes_top(self, limite: int = 5) -> List[tuple]:
        clientes_ordenados = sorted(
            self._clientes.values(),
            key=lambda c: c.obtener_total_compras(),
            reverse=True
        )
        
        return [(c.nombre, c.cedula, c.obtener_total_compras()) 
                for c in clientes_ordenados[:limite]]
    
    def obtener_facturas_por_rango_fecha(self, fecha_inicio: datetime, fecha_fin: datetime) -> List[Factura]:
        facturas_filtradas = []
        
        for factura in self._facturas.values():
            if fecha_inicio <= factura.fecha <= fecha_fin:
                facturas_filtradas.append(factura)
        
        return facturas_filtradas
    
    # ==================== UTILIDADES ====================
    
    def limpiar_datos(self) -> None:
        self._clientes.clear()
        self._facturas.clear()
        self._productos.clear()
    
    def __str__(self) -> str:
        return (f"Sistema CRUD - Clientes: {len(self._clientes)}, "
                f"Facturas: {len(self._facturas)}, "
                f"Productos: {len(self._productos)}")