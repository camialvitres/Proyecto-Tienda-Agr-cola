import unittest
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from crud import CRUDSistema
from modelo import Fertilizante, ControlPlagas, Antibiotico, TipoAnimal


class TestCRUDClientes(unittest.TestCase):
    
    def setUp(self):
        self.crud = CRUDSistema()
    
    def test_crear_cliente(self):
        cliente = self.crud.crear_cliente("Juan Pérez", "1234567890")
        
        self.assertEqual(cliente.nombre, "Juan Pérez")
        self.assertEqual(cliente.cedula, "1234567890")
    
    def test_crear_cliente_duplicado(self):
        self.crud.crear_cliente("Juan Pérez", "1234567890")
        
        with self.assertRaises(ValueError):
            self.crud.crear_cliente("Pedro García", "1234567890")
    
    def test_obtener_cliente(self):
        self.crud.crear_cliente("María López", "9876543210")
        
        cliente = self.crud.obtener_cliente("9876543210")
        
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente.nombre, "María López")
    
    def test_obtener_cliente_inexistente(self):
        cliente = self.crud.obtener_cliente("0000000000")
        
        self.assertIsNone(cliente)
    
    def test_buscar_por_cedula(self):
        self.crud.crear_cliente("Carlos Ramírez", "1112223334")
        
        resultado = self.crud.buscar_por_cedula("1112223334")
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['cliente'].nombre, "Carlos Ramírez")
        self.assertEqual(resultado['total_facturas'], 0)
    
    def test_listar_clientes(self):
        self.crud.crear_cliente("Cliente 1", "1111111111")
        self.crud.crear_cliente("Cliente 2", "2222222222")
        self.crud.crear_cliente("Cliente 3", "3333333333")
        
        clientes = self.crud.listar_clientes()
        
        self.assertEqual(len(clientes), 3)
    
    def test_actualizar_cliente(self):
        self.crud.crear_cliente("Juan Pérez", "1234567890")
        
        resultado = self.crud.actualizar_cliente("1234567890", "Juan Carlos Pérez")
        
        self.assertTrue(resultado)
        cliente = self.crud.obtener_cliente("1234567890")
        self.assertEqual(cliente.nombre, "Juan Carlos Pérez")
    
    def test_eliminar_cliente(self):
        self.crud.crear_cliente("Ana García", "5555555555")
        
        resultado = self.crud.eliminar_cliente("5555555555")
        
        self.assertTrue(resultado)
        self.assertIsNone(self.crud.obtener_cliente("5555555555"))


class TestCRUDFacturas(unittest.TestCase):
    
    def setUp(self):
        self.crud = CRUDSistema()
        self.crud.crear_cliente("Test Cliente", "1234567890")
    
    def test_crear_factura(self):
        factura = self.crud.crear_factura("F001", "1234567890")
        
        self.assertEqual(factura.numero_factura, "F001")
    
    def test_crear_factura_sin_cliente(self):
        with self.assertRaises(ValueError):
            self.crud.crear_factura("F002", "0000000000")
    
    def test_crear_factura_duplicada(self):
        self.crud.crear_factura("F001", "1234567890")
        
        with self.assertRaises(ValueError):
            self.crud.crear_factura("F001", "1234567890")
    
    def test_obtener_factura(self):
        self.crud.crear_factura("F001", "1234567890")
        
        factura = self.crud.obtener_factura("F001")
        
        self.assertIsNotNone(factura)
        self.assertEqual(factura.numero_factura, "F001")
    
    def test_listar_facturas(self):
        self.crud.crear_cliente("Cliente 2", "9999999999")
        
        self.crud.crear_factura("F001", "1234567890")
        self.crud.crear_factura("F002", "1234567890")
        self.crud.crear_factura("F003", "9999999999")
        
        facturas = self.crud.listar_facturas()
        
        self.assertEqual(len(facturas), 3)
    
    def test_eliminar_factura(self):
        self.crud.crear_factura("F001", "1234567890")
        
        resultado = self.crud.eliminar_factura("F001")
        
        self.assertTrue(resultado)
        self.assertIsNone(self.crud.obtener_factura("F001"))


class TestCRUDProductos(unittest.TestCase):
    
    def setUp(self):
        self.crud = CRUDSistema()
    
    def test_agregar_producto_inventario(self):
        fertilizante = Fertilizante(
            "Abono Test",
            50000,
            "ICA-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        
        self.crud.agregar_producto_inventario(fertilizante)
        
        productos = self.crud.listar_productos()
        self.assertEqual(len(productos), 1)
    
    def test_buscar_producto_por_nombre(self):
        control = ControlPlagas("Insecticida Test", 75000, "ICA-100", 20, 7)
        self.crud.agregar_producto_inventario(control)
        
        producto = self.crud.buscar_producto_por_nombre("Insecticida Test")
        
        self.assertIsNotNone(producto)
        self.assertEqual(producto.nombre, "Insecticida Test")
    
    def test_buscar_producto_inexistente(self):
        producto = self.crud.buscar_producto_por_nombre("Producto Falso")
        
        self.assertIsNone(producto)


class TestCRUDIntegracion(unittest.TestCase):
    
    def setUp(self):
        self.crud = CRUDSistema()
    
    def test_flujo_completo_venta(self):
        self.crud.crear_cliente("Pedro Martínez", "1234567890")
        
        fertilizante = Fertilizante(
            "Abono Premium",
            50000,
            "ICA-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        control = ControlPlagas("Insecticida Pro", 75000, "ICA-PLG-001", 20, 7)
        
        self.crud.agregar_producto_inventario(fertilizante)
        self.crud.agregar_producto_inventario(control)
        
        factura = self.crud.crear_factura("F001", "1234567890")
        
        self.crud.agregar_producto_a_factura("F001", fertilizante, 2)
        self.crud.agregar_producto_a_factura("F001", control, 1)
        
        resultado = self.crud.buscar_por_cedula("1234567890")
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado['total_facturas'], 1)
        self.assertEqual(len(resultado['productos_comprados']), 2)
        
        cliente = resultado['cliente']
        self.assertEqual(cliente.obtener_total_compras(), 175000)
    
    def test_buscar_por_cedula_con_multiples_facturas(self):
        self.crud.crear_cliente("Ana López", "9876543210")
        
        fertilizante = Fertilizante("Abono", 50000, "ICA-001", 15, datetime.now())
        antibiotico = Antibiotico("Penicilina", 120000, 500, TipoAnimal.BOVINOS)
        
        self.crud.crear_factura("F001", "9876543210")
        self.crud.crear_factura("F002", "9876543210")
        
        self.crud.agregar_producto_a_factura("F001", fertilizante, 1)
        self.crud.agregar_producto_a_factura("F002", antibiotico, 2)
        
        resultado = self.crud.buscar_por_cedula("9876543210")
        
        self.assertEqual(resultado['total_facturas'], 2)
        self.assertEqual(resultado['total_gastado'], 290000)
        self.assertEqual(len(resultado['productos_comprados']), 2)
    
    def test_obtener_reporte_completo(self):
        self.crud.crear_cliente("Cliente 1", "1111111111")
        self.crud.crear_cliente("Cliente 2", "2222222222")
        
        fertilizante = Fertilizante("Abono", 50000, "ICA-001", 15, datetime.now())
        self.crud.agregar_producto_inventario(fertilizante)
        
        self.crud.crear_factura("F001", "1111111111")
        self.crud.agregar_producto_a_factura("F001", fertilizante, 2)
        
        reporte = self.crud.obtener_reporte_completo()
        
        self.assertEqual(reporte['total_clientes'], 2)
        self.assertEqual(reporte['total_facturas'], 1)
        self.assertEqual(reporte['total_productos'], 1)
        self.assertEqual(reporte['ventas_totales'], 100000)
    
    def test_obtener_clientes_top(self):
        self.crud.crear_cliente("Cliente Rico", "1111111111")
        self.crud.crear_cliente("Cliente Pobre", "2222222222")
        
        fertilizante = Fertilizante("Abono", 50000, "ICA-001", 15, datetime.now())
        
        self.crud.crear_factura("F001", "1111111111")
        self.crud.agregar_producto_a_factura("F001", fertilizante, 10)
        
        self.crud.crear_factura("F002", "2222222222")
        self.crud.agregar_producto_a_factura("F002", fertilizante, 1)
        
        top_clientes = self.crud.obtener_clientes_top(2)
        
        self.assertEqual(len(top_clientes), 2)
        self.assertEqual(top_clientes[0][0], "Cliente Rico")
        self.assertEqual(top_clientes[0][2], 500000)


def suite():
    test_suite = unittest.TestSuite()
    test_suite.addTest(unittest.makeSuite(TestCRUDClientes))
    test_suite.addTest(unittest.makeSuite(TestCRUDFacturas))
    test_suite.addTest(unittest.makeSuite(TestCRUDProductos))
    test_suite.addTest(unittest.makeSuite(TestCRUDIntegracion))
    return test_suite


if __name__ == '__main__':
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())