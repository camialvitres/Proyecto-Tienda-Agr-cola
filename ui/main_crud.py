from datetime import datetime, timedelta
from crud import CRUDSistema
from modelo import Fertilizante, ControlPlagas, Antibiotico, TipoAnimal


def imprimir_menu():
    print("\n" + "="*70)
    print(" SISTEMA DE FACTURACIÓN - TIENDA AGRÍCOLA ".center(70))
    print("="*70)
    print("1.  Registrar Cliente")
    print("2.  Buscar Cliente por Cédula")
    print("3.  Listar Todos los Clientes")
    print("4.  Actualizar Cliente")
    print("5.  Eliminar Cliente")
    print("6.  Crear Factura")
    print("7.  Agregar Producto a Factura")
    print("8.  Ver Factura")
    print("9.  Listar Todas las Facturas")
    print("10. Ver Reporte General del Sistema")
    print("11. Ver Clientes Top (Mayores Compradores)")
    print("12. Cargar Datos de Ejemplo")
    print("0.  Salir")
    print("="*70)


def registrar_cliente(crud: CRUDSistema):
    print("\n--- REGISTRAR CLIENTE ---")
    nombre = input("Nombre completo: ").strip()
    cedula = input("Cédula: ").strip()
    
    try:
        cliente = crud.crear_cliente(nombre, cedula)
        print(f"✓ Cliente registrado exitosamente: {cliente}")
    except ValueError as e:
        print(f"✗ Error: {e}")


def buscar_cliente(crud: CRUDSistema):
    print("\n--- BUSCAR CLIENTE POR CÉDULA ---")
    cedula = input("Ingrese la cédula: ").strip()
    
    resultado = crud.buscar_por_cedula(cedula)
    
    if not resultado:
        print(f"✗ No se encontró ningún cliente con cédula {cedula}")
        return
    
    cliente = resultado['cliente']
    print("\n" + "="*70)
    print(f"Cliente: {cliente.nombre}")
    print(f"Cédula: {cliente.cedula}")
    print(f"Total de facturas: {resultado['total_facturas']}")
    print(f"Total gastado: ${resultado['total_gastado']:,.2f}")
    print("="*70)
    
    if resultado['facturas']:
        print("\nFACTURAS:")
        for i, factura in enumerate(resultado['facturas'], 1):
            print(f"\n  {i}. {factura}")
            print(f"     Fecha: {factura.fecha.strftime('%d/%m/%Y %H:%M')}")
            print(f"     Total: ${factura.valor_total:,.2f}")
    
    if resultado['productos_comprados']:
        print("\nPRODUCTOS COMPRADOS:")
        for item in resultado['productos_comprados']:
            print(f"  • {item['producto'].nombre} x{item['cantidad']} "
                  f"(Factura: {item['factura']}) - ${item['producto'].precio * item['cantidad']:,.2f}")


def listar_clientes(crud: CRUDSistema):
    print("\n--- LISTADO DE CLIENTES ---")
    clientes = crud.listar_clientes()
    
    if not clientes:
        print("No hay clientes registrados")
        return
    
    print(f"\nTotal de clientes: {len(clientes)}\n")
    for i, cliente in enumerate(clientes, 1):
        print(f"{i}. {cliente}")
        print(f"   Total compras: ${cliente.obtener_total_compras():,.2f}")
        print(f"   Facturas: {cliente.obtener_cantidad_facturas()}")


def actualizar_cliente(crud: CRUDSistema):
    print("\n--- ACTUALIZAR CLIENTE ---")
    cedula = input("Cédula del cliente: ").strip()
    
    cliente = crud.obtener_cliente(cedula)
    if not cliente:
        print(f"✗ No existe un cliente con cédula {cedula}")
        return
    
    print(f"Cliente actual: {cliente.nombre}")
    nuevo_nombre = input("Nuevo nombre (Enter para mantener): ").strip()
    
    if nuevo_nombre:
        if crud.actualizar_cliente(cedula, nuevo_nombre):
            print("✓ Cliente actualizado exitosamente")
        else:
            print("✗ Error al actualizar")


def eliminar_cliente(crud: CRUDSistema):
    print("\n--- ELIMINAR CLIENTE ---")
    cedula = input("Cédula del cliente a eliminar: ").strip()
    
    cliente = crud.obtener_cliente(cedula)
    if not cliente:
        print(f"✗ No existe un cliente con cédula {cedula}")
        return
    
    confirmacion = input(f"¿Está seguro de eliminar a {cliente.nombre}? (s/n): ").strip().lower()
    
    if confirmacion == 's':
        if crud.eliminar_cliente(cedula):
            print("✓ Cliente eliminado exitosamente")
        else:
            print("✗ Error al eliminar")
    else:
        print("Operación cancelada")


def crear_factura(crud: CRUDSistema):
    print("\n--- CREAR FACTURA ---")
    numero_factura = input("Número de factura: ").strip()
    cedula = input("Cédula del cliente: ").strip()
    
    try:
        factura = crud.crear_factura(numero_factura, cedula)
        print(f"✓ Factura creada exitosamente: {factura}")
    except ValueError as e:
        print(f"✗ Error: {e}")


def ver_factura(crud: CRUDSistema):
    print("\n--- VER FACTURA ---")
    numero = input("Número de factura: ").strip()
    
    factura = crud.obtener_factura(numero)
    
    if not factura:
        print(f"✗ No se encontró la factura {numero}")
        return
    
    print(factura.obtener_detalle())


def listar_facturas(crud: CRUDSistema):
    print("\n--- LISTADO DE FACTURAS ---")
    facturas = crud.listar_facturas()
    
    if not facturas:
        print("No hay facturas registradas")
        return
    
    print(f"\nTotal de facturas: {len(facturas)}\n")
    for i, factura in enumerate(facturas, 1):
        print(f"{i}. {factura}")


def ver_reporte(crud: CRUDSistema):
    print("\n--- REPORTE GENERAL DEL SISTEMA ---")
    reporte = crud.obtener_reporte_completo()
    
    print("="*70)
    print(f"Total de clientes: {reporte['total_clientes']}")
    print(f"Total de facturas: {reporte['total_facturas']}")
    print(f"Total de productos en inventario: {reporte['total_productos']}")
    print(f"Ventas totales: ${reporte['ventas_totales']:,.2f}")
    print("="*70)


def ver_clientes_top(crud: CRUDSistema):
    print("\n--- TOP CLIENTES (MAYORES COMPRADORES) ---")
    top = crud.obtener_clientes_top(5)
    
    if not top:
        print("No hay datos suficientes")
        return
    
    print("\n" + "="*70)
    for i, (nombre, cedula, total) in enumerate(top, 1):
        print(f"{i}. {nombre} (CC: {cedula}) - ${total:,.2f}")
    print("="*70)


def cargar_datos_ejemplo(crud: CRUDSistema):
    print("\n--- CARGANDO DATOS DE EJEMPLO ---")
    
    try:
        crud.crear_cliente("Carlos Rodríguez", "1234567890")
        crud.crear_cliente("María González", "9876543210")
        crud.crear_cliente("Juan Martínez", "5555555555")
        print("✓ Clientes creados")
        
        fertilizante1 = Fertilizante(
            "Abono Orgánico Premium",
            50000,
            "ICA-FER-001",
            15,
            datetime.now() - timedelta(days=10)
        )
        
        fertilizante2 = Fertilizante(
            "Compost Enriquecido",
            35000,
            "ICA-FER-002",
            30,
            datetime.now() - timedelta(days=25)
        )
        
        control1 = ControlPlagas("Insecticida Ultra", 75000, "ICA-PLG-001", 20, 7)
        control2 = ControlPlagas("Fungicida Preventivo", 60000, "ICA-PLG-002", 15, 14)
        
        antibiotico1 = Antibiotico("Penicilina Veterinaria", 120000, 500, TipoAnimal.BOVINOS)
        antibiotico2 = Antibiotico("Amoxicilina Porcinos", 95000, 450, TipoAnimal.PORCINOS)
        
        crud.agregar_producto_inventario(fertilizante1)
        crud.agregar_producto_inventario(fertilizante2)
        crud.agregar_producto_inventario(control1)
        crud.agregar_producto_inventario(control2)
        crud.agregar_producto_inventario(antibiotico1)
        crud.agregar_producto_inventario(antibiotico2)
        print("✓ Productos agregados al inventario")
        
        factura1 = crud.crear_factura("FAC-001", "1234567890")
        crud.agregar_producto_a_factura("FAC-001", fertilizante1, 2)
        crud.agregar_producto_a_factura("FAC-001", control1, 1)
        
        factura2 = crud.crear_factura("FAC-002", "9876543210")
        crud.agregar_producto_a_factura("FAC-002", antibiotico1, 1)
        crud.agregar_producto_a_factura("FAC-002", fertilizante2, 3)
        
        factura3 = crud.crear_factura("FAC-003", "1234567890")
        crud.agregar_producto_a_factura("FAC-003", control2, 2)
        crud.agregar_producto_a_factura("FAC-003", antibiotico2, 1)
        
        print("✓ Facturas creadas y productos agregados")
        
        print("\n✓ DATOS DE EJEMPLO CARGADOS EXITOSAMENTE")
        print(f"  • 3 Clientes registrados")
        print(f"  • 6 Productos en inventario")
        print(f"  • 3 Facturas creadas")
        
    except Exception as e:
        print(f"✗ Error al cargar datos: {e}")


def main():
    crud = CRUDSistema()
    
    print("\n" + "="*70)
    print(" BIENVENIDO AL SISTEMA DE FACTURACIÓN ".center(70))
    print(" TIENDA AGRÍCOLA ".center(70))
    print("="*70)
    
    while True:
        imprimir_menu()
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            registrar_cliente(crud)
        elif opcion == "2":
            buscar_cliente(crud)
        elif opcion == "3":
            listar_clientes(crud)
        elif opcion == "4":
            actualizar_cliente(crud)
        elif opcion == "5":
            eliminar_cliente(crud)
        elif opcion == "6":
            crear_factura(crud)
        elif opcion == "7":
            print("\n✗ Funcionalidad no implementada en consola")
            print("Use la interfaz web (index.html) para agregar productos")
        elif opcion == "8":
            ver_factura(crud)
        elif opcion == "9":
            listar_facturas(crud)
        elif opcion == "10":
            ver_reporte(crud)
        elif opcion == "11":
            ver_clientes_top(crud)
        elif opcion == "12":
            cargar_datos_ejemplo(crud)
        elif opcion == "0":
            print("\n¡Gracias por usar el sistema!")
            print("="*70)
            break
        else:
            print("\n✗ Opción no válida")
        
        input("\nPresione ENTER para continuar...")


if __name__ == "__main__":
    main()