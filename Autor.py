class Autor:
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome
        self.prox = None 

    def __str__(self):
        return f"{self.nome} (ID: {self.id})"