from modelo.producto import Producto


class Antibiotico(Producto):
    TIPOS_VALIDOS = ("bovinos", "caprinos", "porcinos")

    def __init__(self, nombre, dosis, tipo_animal, precio):
        super().__init__(nombre, precio)
        if dosis is None or not (400 <= dosis <= 600):
            raise ValueError("La dosis debe estar entre 400 y 600 kg")
        if tipo_animal not in self.TIPOS_VALIDOS:
            raise ValueError("Tipo de animal no válido")
        self.dosis = dosis
        self.tipo_animal = tipo_animal
