from abc import ABC, abstractmethod


class Vehiculo(ABC):
    """
    Clase abstracta que representa un vehículo genérico.
    Implementa encapsulamiento con atributos privados y propiedades.
    """
    
    def __init__(self, marca: str, modelo: str, precio_base: float):
        """
        Constructor con validación de precio_base.
        
        Args:
            marca: Marca del vehículo
            modelo: Modelo del vehículo
            precio_base: Precio base antes de impuestos
            
        Raises:
            ValueError: Si precio_base <= 0
        """
        if precio_base <= 0:
            raise ValueError("El precio base debe ser mayor que 0")
        
        self._marca = marca
        self._modelo = modelo
        self._precio_base = precio_base
    
    # Propiedades de solo lectura (Encapsulamiento)
    @property
    def marca(self) -> str:
        """Retorna la marca del vehículo (solo lectura)."""
        return self._marca
    
    @property
    def modelo(self) -> str:
        """Retorna el modelo del vehículo (solo lectura)."""
        return self._modelo
    
    @property
    def precio_base(self) -> float:
        """Retorna el precio base del vehículo (solo lectura)."""
        return self._precio_base
    
    @abstractmethod
    def impuesto(self) -> float:
        """
        Método abstracto que debe ser implementado por las clases hijas.
        Calcula el impuesto según el tipo de vehículo.
        
        Returns:
            float: Monto del impuesto
        """
        pass
    
    def precio_final(self) -> float:
        """
        Calcula el precio final del vehículo (precio_base + impuesto).
        
        Returns:
            float: Precio final con impuestos incluidos
        """
        return self._precio_base + self.impuesto()
    
    def ficha(self) -> str:
        """
        Genera una ficha descriptiva del vehículo.
        
        Returns:
            str: Descripción del vehículo
        """
        return (f"Marca: {self._marca}\n"
                f"Modelo: {self._modelo}\n"
                f"Precio Base: ${self._precio_base:,.2f}\n"
                f"Impuesto: ${self.impuesto():,.2f}\n"
                f"Precio Final: ${self.precio_final():,.2f}")
    
    def __str__(self) -> str:
        """Representación en string del vehículo."""
        return f"{self._marca} {self._modelo} - ${self.precio_final():,.2f}"
```

## 2. automovil.py (Clase hija)

```python:/Users/rosasdoneloy/Desktop/Concesionario/automovil.py
from vehiculo import Vehiculo


class Automovil(Vehiculo):
    """
    Clase que representa un automóvil.
    Hereda de Vehiculo e implementa cálculo específico de impuesto.
    """
    
    def __init__(self, marca: str, modelo: str, precio_base: float, puertas: int):
        """
        Constructor de Automóvil.
        
        Args:
            marca: Marca del automóvil
            modelo: Modelo del automóvil
            precio_base: Precio base antes de impuestos
            puertas: Número de puertas
            
        Raises:
            ValueError: Si puertas <= 0
        """
        super().__init__(marca, modelo, precio_base)
        
        if puertas <= 0:
            raise ValueError("El número de puertas debe ser mayor que 0")
        
        self._puertas = puertas
    
    @property
    def puertas(self) -> int:
        """Retorna el número de puertas (solo lectura)."""
        return self._puertas
    
    def impuesto(self) -> float:
        """
        Calcula el impuesto del automóvil:
        - 8% del precio base
        - Si tiene 5 puertas, se resta 1% del precio base
        
        Returns:
            float: Monto del impuesto
        """
        impuesto_base = self._precio_base * 0.08
        
        if self._puertas == 5:
            descuento = self._precio_base * 0.01
            impuesto_base -= descuento
        
        return impuesto_base
    
    def ficha(self) -> str:
        """
        Genera una ficha descriptiva del automóvil incluyendo puertas.
        
        Returns:
            str: Descripción completa del automóvil
        """
        ficha_base = super().ficha()
        return f"=== AUTOMÓVIL ===\n{ficha_base}\nPuertas: {self._puertas}"
    
    def __str__(self) -> str:
        """Representación en string del automóvil."""
        return f"Automóvil {self._marca} {self._modelo} ({self._puertas}p) - ${self.precio_final():,.2f}"
```

## 3. moto.py (Clase hija)

```python:/Users/rosasdoneloy/Desktop/Concesionario/moto.py
from vehiculo import Vehiculo


class Moto(Vehiculo):
    """
    Clase que representa una motocicleta.
    Hereda de Vehiculo e implementa cálculo específico de impuesto.
    """
    
    def __init__(self, marca: str, modelo: str, precio_base: float, cc: int):
        """
        Constructor de Moto.
        
        Args:
            marca: Marca de la moto
            modelo: Modelo de la moto
            precio_base: Precio base antes de impuestos
            cc: Cilindraje en centímetros cúbicos
            
        Raises:
            ValueError: Si cc <= 0
        """
        super().__init__(marca, modelo, precio_base)
        
        if cc <= 0:
            raise ValueError("El cilindraje debe ser mayor que 0")
        
        self._cc = cc
    
    @property
    def cc(self) -> int:
        """Retorna el cilindraje (solo lectura)."""
        return self._cc
    
    def impuesto(self) -> float:
        """
        Calcula el impuesto de la moto según cilindraje:
        - Si cc <= 250: 5% del precio base
        - Si cc > 250: 9% del precio base
        
        Returns:
            float: Monto del impuesto
        """
        if self._cc <= 250:
            return self._precio_base * 0.05
        else:
            return self._precio_base * 0.09
    
    def ficha(self) -> str:
        """
        Genera una ficha descriptiva de la moto incluyendo cilindraje.
        
        Returns:
            str: Descripción completa de la moto
        """
        ficha_base = super().ficha()
        return f"=== MOTOCICLETA ===\n{ficha_base}\nCilindraje: {self._cc} cc"
    
    def __str__(self) -> str:
        """Representación en string de la moto."""
        return f"Moto {self._marca} {self._modelo} ({self._cc}cc) - ${self.precio_final():,.2f}"
```

## 4. main.py (Script principal)

```python:/Users/rosasdoneloy/Desktop/Concesionario/main.py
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

    # Crear instancias de vehículos
    vehiculos = [
        Automovil("Toyota", "Corolla", 25000, 4),
        Automovil("Ford", "Mustang", 50000, 2),
        Moto("Honda", "CBR 600", 12000, 600),
        Moto("Yamaha", "MT-07", 10000, 700),
    ]

    # Imprimir fichas de todos los vehículos
    for vehiculo in vehiculos:
        print(vehiculo)
        print(vehiculo.ficha())
        print("-" * 20)


if __name__ == "__main__":
    main()
```
