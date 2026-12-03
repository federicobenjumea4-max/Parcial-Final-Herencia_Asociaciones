from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.control_plagas import ControlPlagas
from modelo.antibiotico import Antibiotico

cliente = Cliente("Juan", "1088")
factura1 = Factura("2023-04-18", cliente)
factura2 = Factura("2023-04-20", cliente)

plaga = ControlPlagas("ICA-1", "Plaguicida", 15, 50000, 10)
antibiotico = Antibiotico("Penicilina", 500, "porcinos", 30000)

factura1.agregar_producto(plaga)
factura1.agregar_producto(antibiotico)

print(factura1.valor_total)