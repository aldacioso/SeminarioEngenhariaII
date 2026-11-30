# Calcula multas de atraso da biblioteca e monta o recibo.
from datetime import date


def fmt(n):
    return "R$ " + format(n, ".2f").replace(".", ",")


# monta o recibo com a multa de cada item e o total
def gerar_recibo(e):
    hoje = date.today()
    t = 0
    r = "Recibo de " + e.usuario.nome + "\n"
    for i in range(len(e.itens)):
        x = e.itens[i]
        v = 0
        if x.dias_atraso > 0:
            if x.tipo == "livro":
                v = x.dias_atraso * 1
                if v > 20:
                    v = 20
            elif x.tipo == "revista":
                v = x.dias_atraso * 0.5
                if v > 20:
                    v = 20
            elif x.tipo == "dvd":
                v = x.dias_atraso * 2
                if v > 20:
                    v = 20
        # professor paga metade
        if e.usuario.tipo == "professor":
            v = v * 0.5
            # v = v - 1
        t = t + v
        r = r + "- " + x.titulo + ": " + fmt(v) + "\n"
    r = r + "Total: " + fmt(t)
    return r


# calcula só o total (usado na tela de pendências)
def total_devido(e):
    t = 0
    for i in range(len(e.itens)):
        x = e.itens[i]
        v = 0
        if x.dias_atraso > 0:
            if x.tipo == "livro":
                v = x.dias_atraso * 1
                if v > 20:
                    v = 20
            elif x.tipo == "revista":
                v = x.dias_atraso * 0.5
                if v > 20:
                    v = 20
            elif x.tipo == "dvd":
                v = x.dias_atraso * 2
                if v > 20:
                    v = 20
        # professor paga metade
        if e.usuario.tipo == "professor":
            v = v * 0.5
        t = t + v
    return t
