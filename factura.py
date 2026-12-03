class Factura:
    def __init__(self, fecha, cliente):
        if not fecha or cliente is None:
            raise ValueError("Fecha y cliente son obligatorios")
        self.fecha = fecha
        self.cliente = cliente
        self.productos = []
        cliente.agregar_factura(self)

    def agregar_producto(self, producto):
        self.productos.append(producto)

    @property
    def valor_total(self):
        return sum(p.valor for p in self.productos)
