from biblioteca import gerar_recibo
from modelos import Emprestimo, Item, Usuario

emprestimo = Emprestimo(
    Usuario("Ana", "aluno"),
    [
        Item("Clean Code", "livro", 3),
        Item("Revista Tech", "revista", 4),
        Item("Documentário", "dvd", 15),
    ],
)

print(gerar_recibo(emprestimo))
