from livros import Livro
from usuarios import Usuario

class Emprestimo:
    def __init__(self, livro: Livro, usuario: Usuario, ativo: bool = True):
        self.livro = livro
        self.usuario = usuario
        self.ativo = ativo

    @property
    def livro(self):
        print("...Procurando Livro...")
        return self.__livro
    
    @livro.setter
    def livro(self, value):
        if not value:
            raise ValueError("")    
        self.__livro = value

    @property
    def usuario(self):
        print("...Procurando Usuario...")
        return self.__usuario
    
    @usuario.setter
    def usuario(self, value):
        if not value:
            raise ValueError("")    
        self.__usuario = value
    
    def checarAtivo(self):
        if self.ativo:
            return f"O livro -{self.livro.titulo}- nao esta emprestado."
        else:
            return f"O livro -{self.livro.titulo}- esta emprestado."
        
    def devolverLivro(self):
        if self.ativo == True:
            self.ativo = False
            return f"O livro -{self.livro.titulo}- foi devolvido."
        else:
            pass

