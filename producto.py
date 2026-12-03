class Producto:
    def __init__(self, nombre, valor):
        if not nombre or valor is None or valor <= 0:
            raise ValueError("Nombre y valor son obligatorios (valor > 0)")
        self.nombre = nombre
        self.valor = valor
