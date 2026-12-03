from modelo.producto_control import ProductoControl


class ControlFertilizantes(ProductoControl):
    def __init__(self, registro_ica, nombre, frecuencia_aplicacion, valor, fecha_ultima_aplicacion):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        if not fecha_ultima_aplicacion:
            raise ValueError("La fecha de última aplicación es obligatoria")
        self.fecha_ultima_aplicacion = fecha_ultima_aplicacion
