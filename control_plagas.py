from modelo.producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    def __init__(self, registro_ica, nombre, frecuencia_aplicacion, valor, periodo_carencia):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        if periodo_carencia is None or periodo_carencia < 0:
            raise ValueError("El periodo de carencia es obligatorio")
        self.periodo_carencia = periodo_carencia  # en días
