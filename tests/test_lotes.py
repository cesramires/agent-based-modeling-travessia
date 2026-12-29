import unittest

from balsa.lotes import espera_minutos


class TestLotes(unittest.TestCase):
    def test_ultima_vaga(self):
        self.assertEqual(espera_minutos(37, [(4, 20), (14, 18), (24, 20)]), 14)

    def test_perde_segundo_lote(self):
        self.assertEqual(espera_minutos(37, [(4, 20), (14, 17), (24, 20)]), 24)

    def test_embarque_imediato(self):
        self.assertEqual(espera_minutos(0, [(0, 1), (4, 20)]), 0)

    def test_sem_fila_mas_sem_embarque(self):
        self.assertEqual(espera_minutos(0, [(0, 0), (12, 1)]), 12)

    def test_seguimento_insuficiente(self):
        self.assertIsNone(espera_minutos(1, [(4, 1)]))
        self.assertIsNone(espera_minutos(0, []))

    def test_desordem_e_impossibilidades(self):
        for fila, lotes in [(0, [(3, 1), (2, 1)]), (0, [(-1, 2)]),
                            (0, [(1, -1)]), (0, [(True, 1)]), (-1, []), (0.5, [])]:
            with self.subTest(fila=fila, lotes=lotes), self.assertRaises(ValueError):
                espera_minutos(fila, lotes)
