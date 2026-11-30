# Calcula multas de atraso da biblioteca e monta o recibo.


def formatar_moeda(valor):
    return "R$ " + format(valor, ".2f").replace(".", ",")


def calcular_multa_do_item(item, usuario):
    multa = 0
    if item.dias_atraso > 0:
        if item.tipo == "livro":
            multa = item.dias_atraso * 1
            if multa > 20:
                multa = 20
        elif item.tipo == "revista":
            multa = item.dias_atraso * 0.5
            if multa > 20:
                multa = 20
        elif item.tipo == "dvd":
            multa = item.dias_atraso * 2
            if multa > 20:
                multa = 20
    # professor paga metade
    if usuario.tipo == "professor":
        multa = multa * 0.5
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
        multa = 0
        if item.dias_atraso > 0:
            if item.tipo == "livro":
                multa = item.dias_atraso * 1
                if multa > 20:
                    multa = 20
            elif item.tipo == "revista":
                multa = item.dias_atraso * 0.5
                if multa > 20:
                    multa = 20
            elif item.tipo == "dvd":
                multa = item.dias_atraso * 2
                if multa > 20:
                    multa = 20
        # professor paga metade
        if emprestimo.usuario.tipo == "professor":
            multa = multa * 0.5
        total = total + multa
    return total
