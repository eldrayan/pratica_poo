from emprestimo import Emprestimo
from livros import Livro
from usuarios import Usuario


primeirousuario = Usuario("Neumann", "001")
primeirolivro = Livro("A lei do tempo", "Grazzi", "001")
primeiroemprestimo = Emprestimo(primeirolivro, primeirousuario)
print(primeirolivro.checarDisponibilidade())
print(primeiroemprestimo.checarAtivo())
print(primeiroemprestimo.devolverLivro())