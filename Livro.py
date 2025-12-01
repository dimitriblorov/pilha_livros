class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.prox = None 
    def __str__(self):
        return f"'{self.titulo}' - {self.autor.nome}"