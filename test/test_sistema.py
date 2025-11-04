"""
Pruebas Unitarias del Sistema de Facturación
"""

import unittest
from datetime import datetime, timedelta
import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modelo import Cliente, Factura, Fertilizante, ControlPlagas, Antibiotico, TipoAnimal


class TestCliente(unittest.TestCase):
    """Pruebas para la clase Cliente"""
    
    def test_crear_cliente_valido(self):
        """Prueba la creación de un cliente válido"""
        cliente = Cliente("Juan Pérez", "1234567890")
        self.assertEqual(cliente.nombre, "Juan Pérez")
        self.assertEqual(cliente.cedula, "1234567890")
        self.assertEqual(len(cliente.facturas), 0)
    
    def test_cliente_nombre_vacio(self):
        """Prueba que no se puede crear un cliente sin nombre"""
        with self.assertRaises(ValueError):
            Cliente("", "1234567890")
    
    def test_cliente_cedula_vacia(self):
        """Prueba que no se puede crear un cliente sin cédula"""
        with self.assertRaises(ValueError):
            Cliente("Juan Pérez", "")
    
    def test_agregar_factura_a_cliente(self):
        """Prueba agregar facturas a un cliente"""
        cliente = Cliente("María García", "9876543210")
        factura1 = Factura("F001")
        factura2 = Factura("F002")
        
        cliente.agregar_factura(factura1)
        cliente.agregar_factura(factura2)
        
        self.assertEqual(cliente.obtener_cantidad_facturas(), 2)


class TestFertilizante(unittest.TestCase):
    """Pruebas para la clase Fertilizante"""
    
    def test_crear_fertilizante_valido(self):
        """Prueba la creación de un fertilizante válido"""
        fecha = datetime.now() - timedelta(days=10)
        fertilizante = Fertilizante(
            "Abono Orgánico Premium",
            50000.0,
            "ICA-001",
            15,
            fecha
        )
        
        self.assertEqual(fertilizante.nombre, "Abono Orgánico Premium")
        self.assertEqual(fertilizante.precio, 50000.0)
        self.assertEqual(fertilizante.registro_ica, "ICA-001")
        self.assertEqual(fertilizante.frecuencia_aplicacion, 15)
        self.assertEqual(fertilizante.fecha_ultima_aplicacion, fecha)
    
    def test_fertilizante_precio_invalido(self):
        """Prueba que no se puede crear un fertilizante con precio negativo"""
        fecha = datetime.now()
        with self.assertRaises(ValueError):
            Fertilizante("Abono", -100, "ICA-001", 15, fecha)
    
    def test_fertilizante_registro_ica_vacio(self):
        """Prueba que no se puede crear un fertilizante sin registro ICA"""
        fecha = datetime.now()
        with self.assertRaises(ValueError):
            Fertilizante("Abono", 50000, "", 15, fecha)
    
    def test_fertilizante_requiere_aplicacion(self):
        """Prueba la lógica de requerimiento de nueva aplicación"""
        fecha_antigua = datetime.now() - timedelta(days=30)
        fertilizante = Fertilizante("Abono", 50000, "ICA-001", 15, fecha_antigua)
        
        self.assertTrue(fertilizante.requiere_nueva_aplicacion())
    
    def test_fertilizante_no_requiere_aplicacion(self):
        """Prueba que un fertilizante recién aplicado no requiere nueva aplicación"""
        fecha_reciente = datetime.now() - timedelta(days=5)
        fertilizante = Fertilizante("Abono", 50000, "ICA-001", 15, fecha_reciente)
        
        self.assertFalse(fertilizante.requiere_nueva_aplicacion())


class TestControlPlagas(unittest.TestCase):
    """Pruebas para la clase ControlPlagas"""
    
    def test_crear_control_plagas_valido(self):
        """Prueba la creación de un control de plagas válido"""
        control = ControlPlagas(
            "Insecticida Ultra",
            75000.0,
            "ICA-100",
            20,
            7
        )
        
        self.assertEqual(control.nombre, "Insecticida Ultra")
        self.assertEqual(control.precio, 75000.0)
        self.assertEqual(control.registro_ica, "ICA-100")
        self.assertEqual(control.frecuencia_aplicacion, 20)
        self.assertEqual(control.periodo_carencia, 7)
    
    def test_control_plagas_periodo_carencia_negativo(self):
        """Prueba que no se puede crear un control con periodo de carencia negativo"""
        with self.assertRaises(ValueError):
            ControlPlagas("Insecticida", 75000, "ICA-100", 20, -5)
    
    def test_es_seguro_para_cosecha(self):
        """Prueba la verificación de seguridad para cosecha"""
        control = ControlPlagas("Insecticida", 75000, "ICA-100", 20, 7)
        
        self.assertTrue(control.es_seguro_para_cosecha(10))
        self.assertFalse(control.es_seguro_para_cosecha(5))


class TestAntibiotico(unittest.TestCase):
    """Pruebas para la clase Antibiotico"""
    
    def test_crear_antibiotico_valido(self):
        """Prueba la creación de un antibiótico válido"""
        antibiotico = Antibiotico(
            "Penicilina Veterinaria",
            120000.0,
            500.0,
            TipoAnimal.BOVINOS
        )
        
        self.assertEqual(antibiotico.nombre, "Penicilina Veterinaria")
        self.assertEqual(antibiotico.precio, 120000.0)
        self.assertEqual(antibiotico.dosis, 500.0)
        self.assertEqual(antibiotico.tipo_animal, TipoAnimal.BOVINOS)
    
    def test_antibiotico_dosis_invalida_baja(self):
        """Prueba que no se puede crear un antibiótico con dosis menor a 400Kg"""
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 120000, 300, TipoAnimal.BOVINOS)
    
    def test_antibiotico_dosis_invalida_alta(self):
        """Prueba que no se puede crear un antibiótico con dosis mayor a 600Kg"""
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 120000, 700, TipoAnimal.BOVINOS)
    
    def test_antibiotico_compatibilidad_animal(self):
        """Prueba la verificación de compatibilidad con tipo de animal"""
        antibiotico = Antibiotico("Penicilina", 120000, 500, TipoAnimal.BOVINOS)
        
        self.assertTrue(antibiotico.es_compatible_con_animal(TipoAnimal.BOVINOS))
        self.assertFalse(antibiotico.es_compatible_con_animal(TipoAnimal.PORCINOS))


class TestFactura(unittest.TestCase):
    """Pruebas para la clase Factura"""
    
    def test_crear_factura_valida(self):
        """Prueba la creación de una factura válida"""
        factura = Factura("F001")
        
        self.assertEqual(factura.numero_factura, "F001")
        self.assertIsInstance(factura.fecha, datetime)
        self.assertEqual(len(factura.productos), 0)
    
    def test_factura_numero_vacio(self):
        """Prueba que no se puede crear una factura sin número"""
        with self.assertRaises(ValueError):
            Factura("")
    
    def test_agregar_producto_a_factura(self):
        """Prueba agregar productos a una factura"""
        factura = Factura("F001")
        fertilizante = Fertilizante(
            "Abono",
            50000,
            "ICA-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        
        factura.agregar_producto(fertilizante, 2)
        
        self.assertEqual(factura.obtener_cantidad_productos(), 2)
        self.assertEqual(factura.valor_total, 100000)
    
    def test_agregar_multiples_productos(self):
        """Prueba agregar múltiples tipos de productos a una factura"""
        factura = Factura("F002")
        
        fertilizante = Fertilizante(
            "Abono",
            50000,
            "ICA-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        
        control = ControlPlagas("Insecticida", 75000, "ICA-100", 20, 7)
        antibiotico = Antibiotico("Penicilina", 120000, 500, TipoAnimal.BOVINOS)
        
        factura.agregar_producto(fertilizante, 1)
        factura.agregar_producto(control, 2)
        factura.agregar_producto(antibiotico, 1)
        
        self.assertEqual(factura.obtener_cantidad_productos(), 4)
        self.assertEqual(factura.valor_total, 320000)  # 50000 + 150000 + 120000


class TestIntegracionCompleta(unittest.TestCase):
    """Pruebas de integración del sistema completo"""
    
    def test_cliente_con_multiples_facturas(self):
        """Prueba un cliente con múltiples facturas y productos"""
        # Crear cliente
        cliente = Cliente("Pedro Martínez", "1122334455")
        
        # Crear productos
        fertilizante = Fertilizante(
            "Abono Premium",
            50000,
            "ICA-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        
        control = ControlPlagas("Insecticida Pro", 75000, "ICA-100", 20, 7)
        antibiotico = Antibiotico("Amoxicilina", 120000, 450, TipoAnimal.PORCINOS)
        
        # Crear primera factura
        factura1 = Factura("F001")
        factura1.agregar_producto(fertilizante, 2)
        factura1.agregar_producto(control, 1)
        
        # Crear segunda factura
        factura2 = Factura("F002")
        factura2.agregar_producto(antibiotico, 3)
        factura2.agregar_producto(fertilizante, 1)
        
        # Agregar facturas al cliente
        cliente.agregar_factura(factura1)
        cliente.agregar_factura(factura2)
        
        # Verificaciones
        self.assertEqual(cliente.obtener_cantidad_facturas(), 2)
        self.assertEqual(factura1.valor_total, 175000)  # (50000*2) + (75000*1)
        self.assertEqual(factura2.valor_total, 410000)  # (120000*3) + (50000*1)
        self.assertEqual(cliente.obtener_total_compras(), 585000)
    
    def test_herencia_producto_control(self):
        """Prueba la herencia correcta de ProductoControl"""
        fertilizante = Fertilizante(
            "Abono",
            50000,
            "ICA-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        
        control = ControlPlagas("Insecticida", 75000, "ICA-100", 20, 7)
        
        # Ambos deben tener los atributos heredados de ProductoControl
        self.assertTrue(hasattr(fertilizante, 'registro_ica'))
        self.assertTrue(hasattr(fertilizante, 'frecuencia_aplicacion'))
        self.assertTrue(hasattr(control, 'registro_ica'))
        self.assertTrue(hasattr(control, 'frecuencia_aplicacion'))
        
        # Y los atributos de Producto
        self.assertTrue(hasattr(fertilizante, 'nombre'))
        self.assertTrue(hasattr(fertilizante, 'precio'))


def suite():
    """Crea la suite de pruebas"""
    test_suite = unittest.TestSuite()
    test_suite.addTest(unittest.makeSuite(TestCliente))
    test_suite.addTest(unittest.makeSuite(TestFertilizante))
    test_suite.addTest(unittest.makeSuite(TestControlPlagas))
    test_suite.addTest(unittest.makeSuite(TestAntibiotico))
    test_suite.addTest(unittest.makeSuite(TestFactura))
    test_suite.addTest(unittest.makeSuite(TestIntegracionCompleta))
    return test_suite


if __name__ == '__main__':
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())