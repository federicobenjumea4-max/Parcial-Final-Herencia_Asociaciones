import unittest
from modelo.control_plagas import ControlPlagas
from modelo.control_fertilizantes import ControlFertilizantes
from modelo.antibiotico import Antibiotico
from modelo.cliente import Cliente
from modelo.factura import Factura


class TestModelo(unittest.TestCase):

    def test_herencia(self):
        plaga = ControlPlagas("ICA-123", "Insecticida", 15, 50000, 10)
        self.assertEqual(plaga.periodo_carencia, 10)
        self.assertEqual(plaga.registro_ica, "ICA-123")

    def test_fertilizante(self):
        f = ControlFertilizantes("ICA-456", "Abono", 30, 80000, "2023-04-01")
        self.assertEqual(f.fecha_ultima_aplicacion, "2023-04-01")

    def test_antibiotico_dosis_invalida(self):
        with self.assertRaises(ValueError):
            Antibiotico("Oxitetraciclina", 300, "bovinos", 40000)

    def test_antibiotico_tipo_invalido(self):
        with self.assertRaises(ValueError):
            Antibiotico("Oxitetraciclina", 500, "gallinas", 40000)

    def test_atributo_obligatorio(self):
        with self.assertRaises(ValueError):
            Cliente("", "123")

    def test_cliente_con_varias_facturas(self):
        c = Cliente("Juan", "1088")
        Factura("2023-04-18", c)
        Factura("2023-04-20", c)
        self.assertEqual(len(c.facturas), 2)

    def test_total_factura(self):
        c = Cliente("Juan", "1088")
        fac = Factura("2023-04-18", c)
        fac.agregar_producto(ControlPlagas("ICA-1", "Plaguicida", 15, 50000, 10))
        fac.agregar_producto(Antibiotico("Penicilina", 500, "porcinos", 30000))
        self.assertEqual(fac.valor_total, 80000)


if __name__ == "__main__":
    unittest.main()
