from entidades.total import Articulo
from datetime import datetime

class Venta: 
    def __init__ (self, cliente: str, fecha: datetime, articulos: list [Articulo],total: float):
        self.cliente = cliente
        self.fecha = fecha
        self.articulos = articulos
        self.total = total
        
    def calcularTotal(self) -> float:
        total = 0
        for i in self.articulos:
            subtotal = i.precioArticulo * i.articulos
            total += subtotal
        return total
        
        