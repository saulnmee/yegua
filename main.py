from entidades.venta import Venta
from entidades.total import Articulo
from datetime import datetime

nomArt = Articulo ("Queso", 2, 30)

nomArt2 = Articulo ("Chantillin", 5, 100)

total = ""

articulos = [nomArt, nomArt2]

vent = Venta ("Raul",datetime.now(), articulos, total)

precio_total = vent.calcularTotal()

print(f"Los articulos son {nomArt,nomArt2} , el precio de la compra en total es {precio_total}")
print("")