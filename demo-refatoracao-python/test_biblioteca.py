import unittest

from biblioteca import gerar_recibo, total_devido
from modelos import Emprestimo, Item, Usuario


def emprestimo_de(tipo_usuario, itens):
    return Emprestimo(Usuario("Ana", tipo_usuario), itens)


class TestMultas(unittest.TestCase):

    def test_livro_cobra_1_real_por_dia(self):
        emprestimo = emprestimo_de("aluno", [Item("Clean Code", "livro", 3)])
        self.assertEqual(total_devido(emprestimo), 3)

    def test_revista_cobra_50_centavos_por_dia(self):
        emprestimo = emprestimo_de("aluno", [Item("Revista Tech", "revista", 4)])
        self.assertEqual(total_devido(emprestimo), 2)

    def test_dvd_cobra_2_reais_por_dia(self):
        emprestimo = emprestimo_de("aluno", [Item("Documentário", "dvd", 5)])
        self.assertEqual(total_devido(emprestimo), 10)

    def test_multa_de_cada_item_tem_teto_de_20_reais(self):
        emprestimo = emprestimo_de("aluno", [Item("Refatoração", "livro", 30)])
        self.assertEqual(total_devido(emprestimo), 20)

    def test_professor_paga_metade(self):
        emprestimo = emprestimo_de("professor", [Item("Documentário", "dvd", 5)])
        self.assertEqual(total_devido(emprestimo), 5)

    def test_tipo_desconhecido_nao_gera_multa(self):
        emprestimo = emprestimo_de("aluno", [Item("Mapa do Piauí", "mapa", 10)])
        self.assertEqual(total_devido(emprestimo), 0)

    def test_item_no_prazo_nao_gera_multa(self):
        emprestimo = emprestimo_de("aluno", [Item("Clean Code", "livro", 0)])
        self.assertEqual(total_devido(emprestimo), 0)


class TestRecibo(unittest.TestCase):

    def test_recibo_lista_cada_item_e_o_total(self):
        emprestimo = emprestimo_de("aluno", [
            Item("Clean Code", "livro", 3),
            Item("Documentário", "dvd", 15),
        ])
        esperado = (
            "Recibo de Ana\n"
            "- Clean Code: R$ 3,00\n"
            "- Documentário: R$ 20,00\n"
            "Total: R$ 23,00"
        )
        self.assertEqual(gerar_recibo(emprestimo), esperado)

    def test_recibo_sem_itens_mostra_total_zero(self):
        emprestimo = emprestimo_de("professor", [])
        self.assertEqual(gerar_recibo(emprestimo), "Recibo de Ana\nTotal: R$ 0,00")


if __name__ == "__main__":
    unittest.main()
