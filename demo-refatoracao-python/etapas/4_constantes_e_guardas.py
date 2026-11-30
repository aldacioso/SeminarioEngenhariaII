# Calcula multas de atraso da biblioteca e monta o recibo.

MULTA_POR_DIA = {
    "livro": 1.0,
    "revista": 0.5,
    "dvd": 2.0,
}
MULTA_MAXIMA_POR_ITEM = 20
DESCONTO_PROFESSOR = 0.5


def formatar_moeda(valor):
    return "R$ " + format(valor, ".2f").replace(".", ",")


def calcular_multa_do_item(item, usuario):
    if item.dias_atraso <= 0 or item.tipo not in MULTA_POR_DIA:
        return 0
    multa = item.dias_atraso * MULTA_POR_DIA[item.tipo]
    multa = min(multa, MULTA_MAXIMA_POR_ITEM)
    if usuario.tipo == "professor":
        multa = multa * DESCONTO_PROFESSOR
    return multa


def gerar_recibo(emprestimo):
    total = 0
    recibo = "Recibo de " + emprestimo.usuario.nome + "\n"
    for item in emprestimo.itens:
        multa = calcular_multa_do_item(item, emprestimo.usuario)
        total = total + multa
        recibo = recibo + "- " + item.titulo + ": " + formatar_moeda(multa) + "\n"
    recibo = recibo + "Total: " + formatar_moeda(total)
    return recibo


def total_devido(emprestimo):
    total = 0
    for item in emprestimo.itens:
        total = total + calcular_multa_do_item(item, emprestimo.usuario)
    return total
