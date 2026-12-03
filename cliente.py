class Cliente:
    def __init__(self, nombre, cedula):
        if not nombre or not cedula:
            raise ValueError("Nombre y cédula son obligatorios")
        self.nombre = nombre
        self.cedula = cedula
        self.facturas = []  # un cliente tiene muchas facturas

    def agregar_factura(self, factura):
        self.facturas.append(factura)
