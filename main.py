from vehiculo import Vehiculo
from automovil import Automovil
from moto import Moto


def main():
    """
    Función principal que demuestra el uso del sistema de concesionario.
    Aplica polimorfismo al trabajar con una lista de tipo Vehiculo.
    """
    print("=" * 60)
    print("SISTEMA DE CONCESIONARIO - POO EN PYTHON")
    print("=" * 60)
    print()
    
    # Crear inventario de vehículos (lista polimórfica)
    inventario: list[Vehiculo] = [
        # 2 Automóviles (uno de 5 puertas, otro de 4)
        Automovil("Toyota", "Corolla", 25000.00, 5),
        Automovil("Honda", "Civic", 28000.00, 4),
        
        # 2 Motos (una <= 250cc, otra > 250cc)
        Moto("Yamaha", "YBR 125", 3500.00, 125),
        Moto("Kawasaki", "Ninja 400", 8500.00, 400)
    ]
    
    print("INVENTARIO DEL CONCESIONARIO")
    print("-" * 60)
    print()
    
    # Recorrer inventario e imprimir cada vehículo (Polimorfismo)
    for i, vehiculo in enumerate(inventario, 1):
        print(f"VEHÍCULO #{i}")
        print(vehiculo.ficha())
        print()
    
    # Calcular total del inventario
    total_inventario = sum(vehiculo.precio_final() for vehiculo in inventario)
    
    print("=" * 60)
    print(f"TOTAL DEL INVENTARIO: ${total_inventario:,.2f}")
    print("=" * 60)
    print()
    
    # Demostración adicional de polimorfismo
    print("RESUMEN RÁPIDO (usando __str__):")
    print("-" * 60)
    for vehiculo in inventario:
        print(f"  • {vehiculo}")
    print()
    
    # Demostración de encapsulamiento
    print("DEMOSTRACIÓN DE ENCAPSULAMIENTO:")
    print("-" * 60)
    auto = inventario[0]
    print(f"Marca (propiedad): {auto.marca}")
    print(f"Modelo (propiedad): {auto.modelo}")
    print(f"Precio Base (propiedad): ${auto.precio_base:,.2f}")
    print("(Los atributos privados _marca, _modelo, _precio_base no son accesibles directamente)")
    print()


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"Error de validación: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")
