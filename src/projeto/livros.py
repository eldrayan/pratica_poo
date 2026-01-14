class Livro:
    def __init__(self, titulo: str, autor: str, codigo: str, disponivel: bool = True):
        self.titulo = titulo
        self.autor = autor
        self.__codigo = codigo
        self.disponivel = disponivel

    @property
    def titulo(self):
        print("...Procurando Título...")
        return self.__titulo
        
    @titulo.setter
    def titulo(self, value):
        if not value or not value.strip():
            raise ValueError("")    
        self.__titulo = value

    @property
    def autor(self):
        print("...Procurando Autor...")
        return self.__autor
    
    @autor.setter
    def autor(self, value):
        if not value or not value.strip():
            raise ValueError("")    
        self.__autor = value

    @property
    def codigo(self):
        print("...Procurando Código...")
        return self.__codigo

    @codigo.setter
    def codigo(self, value):
        if not value or not value.strip():
            raise ValueError("")    
        self.__codigo = value

    def checarDisponibilidade(self):
        if self.disponivel:
            return f"O titulo -{self.titulo}- esta disponivel."
        else:
            return f"O titulo -{self.titulo}- não esta disponivel."