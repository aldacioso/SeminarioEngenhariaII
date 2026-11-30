"""Modelos de dados da biblioteca. Não fazem parte da refatoração."""
from dataclasses import dataclass, field


@dataclass
class Usuario:
    nome: str
    tipo: str  # "aluno" ou "professor"


@dataclass
class Item:
    titulo: str
    tipo: str  # "livro", "revista" ou "dvd"
    dias_atraso: int


@dataclass
class Emprestimo:
    usuario: Usuario
    itens: list = field(default_factory=list)
