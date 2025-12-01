class PilhaLivros:
    def __init__(self):
        self.topo = None

    def adicionar(self, livro):
        livro.prox = self.topo
        self.topo = livro

    def remover(self):
        if self.topo is None:
            print("A pilha está vazia :(")
            return None
        removido = self.topo
        self.topo = self.topo.prox
        return removido

    def imprimir(self):
        if self.topo is None:
            print("A pilha está vazia.")
            return

        atual = self.topo
        print("Pilha de livros:")
        while atual is not None:
            print("-", atual)
            atual = atual.prox