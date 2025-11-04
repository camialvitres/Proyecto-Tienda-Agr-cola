"""
Sistema de Facturación - Tienda Agrícola
Programa Principal
"""

from datetime import datetime, timedelta
from modelo import Cliente, Factura, Fertilizante, ControlPlagas, Antibiotico, TipoAnimal


def imprimir_menu():
    """Imprime el menú principal del sistema"""
    print("\n" + "="*60)
    print(" SISTEMA DE FACTURACIÓN - TIENDA AGRÍCOLA ".center(60))
    print("="*60)
    print("1. Crear Cliente")
    print("2. Crear Fertilizante")
    print("3. Crear Control de Plagas")
    print("4. Crear Antibiótico")
    print("5. Crear Factura")
    print("6. Ver Información de Cliente")
    print("7. Ver Detalle de Factura")
    print("8. Ejemplo Completo de Demostración")
    print("9. Salir")
    print("="*60)


def ejemplo_demostracion():
    """
    Función de demostración que crea un ejemplo completo del sistema
    con todos los tipos de productos, cliente y facturas
    """
    print("\n" + "="*60)
    print(" DEMOSTRACIÓN DEL SISTEMA ".center(60))
    print("="*60)
    
    # Crear cliente
    print("\n[1] Creando cliente...")
    cliente = Cliente("Carlos Rodríguez", "1234567890")
    print(f"✓ Cliente creado: {cliente}")
    
    # Crear productos
    print("\n[2] Creando productos...")
    
    # Fertilizantes
    fecha_aplicacion = datetime.now() - timedelta(days=10)
    fertilizante1 = Fertilizante(
        "Abono Orgánico Premium",
        50000.0,
        "ICA-FER-001",
        15,
        fecha_aplicacion
    )
    print(f"✓ Fertilizante 1: {fertilizante1}")
    
    fertilizante2 = Fertilizante(
        "Compost Enriquecido",
        35000.0,
        "ICA-FER-002",
        30,
        datetime.now() - timedelta(days=25)
    )
    print(f"✓ Fertilizante 2: {fertilizante2}")
    
    # Control de Plagas
    control1 = ControlPlagas(
        "Insecticida Ultra Potente",
        75000.0,
        "ICA-PLG-001",
        20,
        7
    )
    print(f"✓ Control de Plagas 1: {control1}")
    
    control2 = ControlPlagas(
        "Fungicida Preventivo",
        60000.0,
        "ICA-PLG-002",
        15,
        14
    )
    print(f"✓ Control de Plagas 2: {control2}")
    
    # Antibióticos
    antibiotico1 = Antibiotico(
        "Penicilina Veterinaria",
        120000.0,
        500.0,
        TipoAnimal.BOVINOS
    )
    print(f"✓ Antibiótico 1: {antibiotico1}")
    
    antibiotico2 = Antibiotico(
        "Amoxicilina para Cerdos",
        95000.0,
        450.0,
        TipoAnimal.PORCINOS
    )
    print(f"✓ Antibiótico 2: {antibiotico2}")
    
    antibiotico3 = Antibiotico(
        "Tetraciclina Caprinos",
        85000.0,
        480.0,
        TipoAnimal.CAPRINOS
    )
    print(f"✓ Antibiótico 3: {antibiotico3}")
    
    # Crear primera factura
    print("\n[3] Creando primera factura...")
    factura1 = Factura("FAC-001", datetime.now() - timedelta(days=5))
    factura1.agregar_producto(fertilizante1, 2)
    factura1.agregar_producto(control1, 1)
    factura1.agregar_producto(antibiotico1, 1)
    
    print(factura1.obtener_detalle())
    
    # Crear segunda factura
    print("\n[4] Creando segunda factura...")
    factura2 = Factura("FAC-002", datetime.now() - timedelta(days=2))
    factura2.agregar_producto(fertilizante2, 3)
    factura2.agregar_producto(control2, 2)
    factura2.agregar_producto(antibiotico2, 2)
    factura2.agregar_producto(antibiotico3, 1)
    
    print(factura2.obtener_detalle())
    
    # Crear tercera factura
    print("\n[5] Creando tercera factura...")
    factura3 = Factura("FAC-003")
    factura3.agregar_producto(fertilizante1, 1)
    factura3.agregar_producto(fertilizante2, 1)
    factura3.agregar_producto(control1, 1)
    factura3.agregar_producto(control2, 1)
    
    print(factura3.obtener_detalle())
    
    # Asociar facturas al cliente
    print("\n[6] Asociando facturas al cliente...")
    cliente.agregar_factura(factura1)
    cliente.agregar_factura(factura2)
    cliente.agregar_factura(factura3)
    
    print(f"✓ Cliente ahora tiene {cliente.obtener_cantidad_facturas()} facturas")
    
    # Mostrar resumen del cliente
    print("\n[7] Resumen del Cliente:")
    print("="*60)
    print(f"Nombre: {cliente.nombre}")
    print(f"Cédula: {cliente.cedula}")
    print(f"Número de facturas: {cliente.obtener_cantidad_facturas()}")
    print(f"Total de compras: ${cliente.obtener_total_compras():,.2f}")
    print("="*60)
    
    # Mostrar información detallada de productos
    print("\n[8] Información Detallada de Productos:")
    print("\n--- FERTILIZANTES ---")
    print(fertilizante1.obtener_informacion())
    print("\n" + fertilizante2.obtener_informacion())
    
    print("\n--- CONTROL DE PLAGAS ---")
    print(control1.obtener_informacion())
    print(f"\n¿Es seguro cosechar después de 10 días? {control1.es_seguro_para_cosecha(10)}")
    print("\n" + control2.obtener_informacion())
    
    print("\n--- ANTIBIÓTICOS ---")
    print(antibiotico1.obtener_informacion())
    print("\n" + antibiotico2.obtener_informacion())
    print("\n" + antibiotico3.obtener_informacion())
    
    print("\n[9] DEMOSTRACIÓN COMPLETADA")
    print("="*60)
    
    # Mostrar evidencia de herencia y composición
    print("\n[10] Evidencia de Herencia y Composición:")
    print("="*60)
    print(f"Fertilizante es instancia de ProductoControl: "
          f"{fertilizante1.__class__.__bases__[0].__name__}")
    print(f"ControlPlagas es instancia de ProductoControl: "
          f"{control1.__class__.__bases__[0].__name__}")
    print(f"Antibiotico es instancia de Producto: "
          f"{antibiotico1.__class__.__bases__[0].__name__}")
    print(f"\nCliente tiene {len(cliente.facturas)} facturas (composición)")
    print(f"Factura 1 tiene {factura1.obtener_cantidad_productos()} productos (composición)")
    print("="*60)


def main():
    """Función principal del programa"""
    
    # Variables para almacenar datos en memoria
    clientes = {}
    productos = {}
    facturas = {}
    
    while True:
        imprimir_menu()
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            print("\n--- CREAR CLIENTE ---")
            nombre = input("Nombre: ").strip()
            cedula = input("Cédula: ").strip()
            try:
                cliente = Cliente(nombre, cedula)
                clientes[cedula] = cliente
                print(f"✓ Cliente creado exitosamente: {cliente}")
            except ValueError as e:
                print(f"✗ Error: {e}")
        
        elif opcion == "8":
            ejemplo_demostracion()
        
        elif opcion == "9":
            print("\n¡Gracias por usar el sistema!")
            print("="*60)
            break
        
        else:
            print("\n✗ Opción no válida. Por favor intente de nuevo.")
    

if __name__ == "__main__":
    print("\n" + "="*60)
    print(" BIENVENIDO AL SISTEMA DE FACTURACIÓN ".center(60))
    print(" TIENDA AGRÍCOLA ".center(60))
    print("="*60)
    print("\nPara ver una demostración completa del sistema,")
    print("seleccione la opción 8 en el menú.")
    
    main()