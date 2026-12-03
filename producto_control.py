from modelo.producto import Producto


class ProductoControl(Producto):
    def __init__(self, registro_ica, nombre, frecuencia_aplicacion, valor):
        super().__init__(nombre, valor)
        if not registro_ica or not frecuencia_aplicacion:
            raise ValueError("Registro ICA y frecuencia son obligatorios")
        self.registro_ica = registro_ica
        self.frecuencia_aplicacion = frecuencia_aplicacion  # en días
