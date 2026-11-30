"""Calcula multas de atraso da biblioteca e monta o recibo."""

MULTA_POR_DIA = {
    "livro": 1.0,
    "revista": 0.5,
    "dvd": 2.0,
}
MULTA_MAXIMA_POR_ITEM = 20
DESCONTO_PROFESSOR = 0.5


def calcular_multa_do_item(item, usuario):
    if item.dias_atraso <= 0 or item.tipo not in MULTA_POR_DIA:
        return 0
    multa = item.dias_atraso * MULTA_POR_DIA[item.tipo]
    multa = min(multa, MULTA_MAXIMA_POR_ITEM)
    if usuario.tipo == "professor":
        multa = multa * DESCONTO_PROFESSOR
    return multa


def calcular_multas(emprestimo):
    return [
        (item, calcular_multa_do_item(item, emprestimo.usuario))
        for item in emprestimo.itens
    ]


def total_devido(emprestimo):
    return sum(multa for _, multa in calcular_multas(emprestimo))


def formatar_moeda(valor):
    return "R$ " + format(valor, ".2f").replace(".", ",")


def gerar_recibo(emprestimo):
    linhas = ["Recibo de " + emprestimo.usuario.nome]
    for item, multa in calcular_multas(emprestimo):
        linhas.append("- " + item.titulo + ": " + formatar_moeda(multa))
    linhas.append("Total: " + formatar_moeda(total_devido(emprestimo)))
    return "\n".join(linhas)
