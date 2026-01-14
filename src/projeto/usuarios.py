class Usuario:
    def __init__(self, nome: str, id_usuario: str):
        self.nome = nome
        self.id_usuario = id_usuario

    @property
    def nome(self):
        print("...Procurando Nome...")
        return self.__nome

    @nome.setter
    def nome(self, value):
        if not value or not value.strip():
            raise ValueError("")    
        self.__nome = value.strip()

    @property
    def id_usuario(self):
        print("...Procurando ID...")
        return self.__id_usuario
    
    @id_usuario.setter
    def id_usuario(self, value):
        if not value or not value.strip():
            raise ValueError("")    
        self.__id_usuario = value.strip()