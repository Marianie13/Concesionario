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
