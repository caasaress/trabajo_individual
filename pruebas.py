from __future__ import annotations
import unittest
from datos import CATALOGO_BASE, Tema, generar_catalogo
from seleccion import seleccion_branch_and_bound, seleccion_dp, seleccion_voraz
from orden import orden_backtracking_exacto, orden_branch_and_bound, orden_voraz_bpm


class TestSetlistOpt(unittest.TestCase):
    def test_dp_y_bnb_coinciden_en_catalogo(self) -> None:
        cap = 720
        res_dp = seleccion_dp(CATALOGO_BASE, cap)
        res_bnb = seleccion_branch_and_bound(CATALOGO_BASE, cap)
        self.assertEqual(res_dp.hype_total, res_bnb.hype_total)
        self.assertLessEqual(res_dp.duracion_total, cap)
        self.assertLessEqual(res_bnb.duracion_total, cap)

    def test_capacidad_cero(self) -> None:
        res = seleccion_dp(CATALOGO_BASE, 0)
        self.assertEqual(res.hype_total, 0)
        self.assertEqual(res.elegidos, [])

    def test_bnb_orden_igual_a_backtracking(self) -> None:
        sub = generar_catalogo(7, semilla=123)
        res_bt = orden_backtracking_exacto(sub)
        res_bnb = orden_branch_and_bound(sub)
        self.assertEqual(res_bt.coste_transicion, res_bnb.coste_transicion)

    def test_voraz_puede_ser_suboptimo(self) -> None:
        casos = [
            Tema("A", "A", 10, 60, 100),
            Tema("B", "B", 20, 100, 102),
            Tema("C", "C", 30, 120, 105),
        ]
        res_voraz = seleccion_voraz(casos, 50)
        res_dp = seleccion_dp(casos, 50)
        self.assertEqual(res_dp.hype_total, 220)
        self.assertGreaterEqual(res_dp.hype_total, res_voraz.hype_total)

    def test_voraz_bpm_no_supera_a_optimo(self) -> None:
        sub = generar_catalogo(6, semilla=7)
        res_v = orden_voraz_bpm(sub)
        res_bnb = orden_branch_and_bound(sub)
        self.assertLessEqual(res_bnb.coste_transicion, res_v.coste_transicion)


if __name__ == "__main__":
    unittest.main()